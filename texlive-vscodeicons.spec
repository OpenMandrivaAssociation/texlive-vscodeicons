%global tl_name vscodeicons
%global tl_revision 79603

Name:		texlive-%{tl_name}
Epoch:		1
Version:	12.19.0
Release:	%{tl_revision}.1
Summary:	Use vscode icons through LaTeX commands
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/vscodeicons
License:	lppl1.3c cc-by-sa-4 mit
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/vscodeicons.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/vscodeicons.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package inspired by twemojis provides commands to use the icons
from the vscode-icons project through LaTeX commands. This relies on
images (PDF from SVG), so no fancy unicode-font stuff is needed and it
should work on every installation.

