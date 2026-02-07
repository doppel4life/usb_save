{
  description = "A python script to save files from a USB";

  inputs = {
    nixpkgs.url = "github:nixos/nixpkgs/nixos-unstable";
  };

  outputs = { self, nixpkgs }:
    let
      # Change this to "aarch64-linux" if you're on ARM (e.g., Raspberry Pi)
      system = "x86_64-linux"; 
      pkgs = import nixpkgs { inherit system; };
      
      # Define your python environment with specific libraries
      myPython = pkgs.python3.withPackages (ps: with ps; [
      ]);
    in
    {
      packages.${system}.default = pkgs.writeShellApplication {
        name = "usb_save"; # This is the command you'll type in terminal
        runtimeInputs = [ myPython pkgs.rsync pkgs.util-linux];
        text = ''
		  export PYTHONPATH="${./.}:''${PYTHONPATH:-}" 
          python3 ${./run.py} "$@"
        '';
      };

      # This allows you to run 'nix run' in this folder
      apps.${system}.default = {
        type = "app";
        program = "${self.packages.${system}.default}/bin/usb_save";
      };
    };
}
