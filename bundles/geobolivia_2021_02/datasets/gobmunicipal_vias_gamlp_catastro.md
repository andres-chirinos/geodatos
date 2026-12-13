---
type: "Dataset"
title: "Vías de la Ciudad Nuestra Señora de La Paz, Bolivia"
description: "muestra las vías que conforman la ciudad de Nuestra Señora de La Paz, información obtenida de la Gobierno Autónomo Municipal de La Paz a fecha noviembre del 2020."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_GobMunicipal.Vias_Gamlp_Catastro"
    title: "Ítem archivado en Archive.org (geobolivia_GobMunicipal.Vias_Gamlp_Catastro)"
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
      es: "Vías de la Ciudad Nuestra Señora de La Paz, Bolivia"
    alt_label:
      - "GobMunicipal:Vias_Gamlp_Catastro"
      - "geobolivia_GobMunicipal.Vias_Gamlp_Catastro"
  distributions:
    - ref: "https://archive.org/download/geobolivia_GobMunicipal.Vias_Gamlp_Catastro/GobMunicipal:Vias_Gamlp_Catastro.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11324351
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Vías de la Ciudad Nuestra Señora de La Paz, Bolivia

muestra las vías que conforman la ciudad de Nuestra Señora de La Paz, información obtenida de la Gobierno Autónomo Municipal de La Paz a fecha noviembre del 2020.

## Ficha técnica

- **Capa original:** `GobMunicipal:Vias_Gamlp_Catastro`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_GobMunicipal.Vias_Gamlp_Catastro`](https://archive.org/details/geobolivia_GobMunicipal.Vias_Gamlp_Catastro)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_GobMunicipal.Vias_Gamlp_Catastro) (`https://archive.org/details/geobolivia_GobMunicipal.Vias_Gamlp_Catastro`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
