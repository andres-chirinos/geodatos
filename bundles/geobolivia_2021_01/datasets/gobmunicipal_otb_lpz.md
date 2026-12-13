---
type: "Dataset"
title: "Organizaciones Territoriales de Base (OTB) Municipio Nuestra Señora de La Paz, Bolivia"
description: "muestra la ubicación de las diferentes organizaciones territoriales de base (OTB) que se encuentran en el municipio de La Paz, los límites solo tienen carácter referencial. Información obtenida del Gobierno Autónomo Municipal de La Paz a noviembre 2020"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_GobMunicipal.OTB_LPZ"
    title: "Ítem archivado en Archive.org (geobolivia_GobMunicipal.OTB_LPZ)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv"
    title: "Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv)"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2021-04-28T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Organizaciones Territoriales de Base (OTB) Municipio Nuestra Señora de La Paz, Bolivia"
    alt_label:
      - "GobMunicipal:OTB_LPZ"
      - "geobolivia_GobMunicipal.OTB_LPZ"
  distributions:
    - ref: "https://archive.org/download/geobolivia_GobMunicipal.OTB_LPZ/GobMunicipal:OTB_LPZ.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2945096
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Organizaciones Territoriales de Base (OTB) Municipio Nuestra Señora de La Paz, Bolivia

muestra la ubicación de las diferentes organizaciones territoriales de base (OTB) que se encuentran en el municipio de La Paz, los límites solo tienen carácter referencial.  Información obtenida del Gobierno Autónomo Municipal de La Paz a noviembre 2020

## Ficha técnica

- **Capa original:** `GobMunicipal:OTB_LPZ`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_GobMunicipal.OTB_LPZ`](https://archive.org/details/geobolivia_GobMunicipal.OTB_LPZ)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_GobMunicipal.OTB_LPZ) (`https://archive.org/details/geobolivia_GobMunicipal.OTB_LPZ`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
