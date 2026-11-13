"""Read pinned IL7RA sources and create a transparent feasibility input bundle.

@author cylovelife
"""

import hashlib
import json
from pathlib import Path

from aidd_agent.domain.proteins import sequence_differences, target_interval


def prepare_il7ra(source: Path, lock_path: Path, output: Path) -> dict[str, object]:
    """Audit actual source bytes before writing a new, never overwritten bundle."""
    if output.exists():
        raise FileExistsError(output)
    lock = json.loads(lock_path.read_text())
    for name, record in lock["sources"].items():
        digest = hashlib.sha256((source / name).read_bytes()).hexdigest()
        if digest != record["sha256"]:
            raise ValueError(f"Source checksum mismatch: {name}")

    # Optional dependencies are loaded only by the protein preparation command.
    from Bio.PDB import PDBIO, MMCIFParser, Select
    from Bio.PDB.Chain import Chain
    from Bio.PDB.MMCIF2Dict import MMCIF2Dict
    from Bio.PDB.Residue import Residue

    entry = json.loads((source / "P16871.json").read_text())
    if entry["primaryAccession"] != "P16871" or entry["organism"]["taxonId"] != 9606:
        raise ValueError("Expected human IL7RA P16871")
    canonical = target_interval(entry["sequence"]["value"], 21, 239)
    if len(canonical) != 219 or (canonical[0], canonical[-1]) != ("E", "D"):
        raise ValueError("Official target boundary mismatch")
    cif = MMCIF2Dict(str(source / "3di3.cif"))
    align = cif["_struct_ref_seq.pdbx_strand_id"].index("B")
    actual = tuple(
        cif[key][align]
        for key in (
            "_struct_ref_seq.pdbx_db_accession",
            "_struct_ref_seq.seq_align_beg",
            "_struct_ref_seq.seq_align_end",
            "_struct_ref_seq.db_align_beg",
            "_struct_ref_seq.db_align_end",
        )
    )
    if actual != ("P16871", "5", "223", "21", "239"):
        raise ValueError("Pinned structure mapping changed; re-audit required")
    polymer = cif["_entity_poly.pdbx_strand_id"].index("B")
    deposited = cif["_entity_poly.pdbx_seq_one_letter_code_can"][polymer].replace("\n", "")
    differences = sequence_differences(canonical, deposited[4:], 21)
    observed = sorted(
        {
            int(residue) + 16
            for chain, residue in zip(
                cif["_atom_site.label_asym_id"], cif["_atom_site.label_seq_id"], strict=True
            )
            if chain == "B" and residue not in {".", "?"}
        }
    )
    glycans = [
        {"uniprot_position": int(position) + 16, "glycan_label_chain": partner}
        for chain, position, partner, kind in zip(
            cif["_struct_conn.ptnr1_label_asym_id"],
            cif["_struct_conn.ptnr1_label_seq_id"],
            cif["_struct_conn.ptnr2_label_asym_id"],
            cif["_struct_conn.conn_type_id"],
            strict=True,
        )
        if chain == "B" and kind == "covale"
    ]
    report: dict[str, object] = {
        "status": "target_preparation_only",
        "canonical_accession": "P16871",
        "canonical_interval": [21, 239],
        "canonical_length": len(canonical),
        "uniprot_entry_audit": entry["entryAudit"],
        "deposited_polymer_length": len(deposited),
        "expression_prefix": deposited[:4],
        "sequence_differences": differences,
        "numbering": {"uniprot": "label_seq_id + 16", "author": "label_seq_id - 4"},
        "observed_residue_count": len(observed),
        "missing_uniprot_positions": sorted(set(range(21, 240)) - set(observed)),
        "resolved_glycans": glycans,
        "uniprot_glycosylation": [f for f in entry["features"] if f["type"] == "Glycosylation"],
        "limitations": [
            "Reference scaffold is not sequence-identical to current canonical target.",
            "Native IL7 partner is omitted from generation; intact context is retained.",
            "Resolved NAG fragments do not represent the complete assay glycoform.",
            "Web receptor.pdb omits glycans; use context.pdb for clash assessment.",
            "No generated binder, refolding result, PAE or official score exists in this bundle.",
            "Native boltzgen check and GPU generation remain required.",
        ],
        "source_lock_sha256": hashlib.sha256(lock_path.read_bytes()).hexdigest(),
    }
    structure = MMCIFParser(QUIET=True).get_structure("3DI3", source / "3di3.cif")

    class ReceptorSelect(Select):
        def accept_chain(self, chain: Chain) -> bool:
            return chain.id == "B"

        def accept_residue(self, residue: Residue) -> bool:
            return residue.id[0] == " "

    output.mkdir(parents=True, exist_ok=False)
    (output / "3di3.cif").write_bytes((source / "3di3.cif").read_bytes())
    (output / "target.fasta").write_text(f">P16871-1_21-239_native_no_tag\n{canonical}\n")
    writer = PDBIO()
    writer.set_structure(structure)
    writer.save(str(output / "context.pdb"))
    writer.save(str(output / "receptor.pdb"), ReceptorSelect())
    (output / "pilot.yaml").write_text(
        "# Reference-scaffold feasibility only; refold against target.fasta before selection.\n"
        "entities:\n  - protein:\n      id: G\n      sequence: 60..100\n"
        "  - file:\n      path: 3di3.cif\n      include:\n"
        "        - chain:\n            id: B\n"
        "        - chain:\n            id: C\n"
        "        - chain:\n            id: D\n"
        "        - chain:\n            id: E\n"
    )
    report["artifacts_sha256"] = {
        p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(output.iterdir())
    }
    (output / "audit.json").write_text(json.dumps(report, indent=2) + "\n")
    return report
