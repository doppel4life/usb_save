{ pkgs ? import <nixpkgs>{} }:

pkgs.mkShell {
	#included pkgs
	buildInputs = [
		(pkgs.python3.withPackages (python-pkgs: [

		]))
	];

	shellHook = ''
		echo "Basic python shell"
		python --version
		'';
}
