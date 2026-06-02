# Milestone 1 — Deep Structure Verification

This milestone defines the validation rules for the archive structure.  
The agent must inspect the ZIP and output either:

- structure_valid
- structure_invalid: err1, err2, ...

Allowed error codes:
empty_instruction, invalid_task_toml, solve1_not_executable, no_solution_py,
multiple_solution_py, no_test_files, forbidden_file_found, nested_zip_found,
unexpected_directory, empty_directory.
