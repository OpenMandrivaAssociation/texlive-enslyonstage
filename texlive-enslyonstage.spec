%global tl_name enslyonstage
%global tl_revision 79831

Name:		texlive-%{tl_name}
Epoch:		1
Version:	2.0
Release:	%{tl_revision}.1
Summary:	Document class for M1/M2 biosciences internship reports at ENS de Lyon
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/enslyonstage
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/enslyonstage.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/enslyonstage.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
LaTeX2e document class for writing M1 and M2 internship reports
following the formatting guidelines of Ecole Normale Superieure de Lyon
(ENS de Lyon) Biosciences Master programme.

