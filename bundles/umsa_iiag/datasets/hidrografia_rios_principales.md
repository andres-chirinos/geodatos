---
type: "Dataset"
title: "Rios_Principales"
description: "Capa vectorial Hidrografia:Rios Principales de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "umsa_iiag"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_umsa_iiag_hidrografia_rios_principales"
    title: "Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_hidrografia_rios_principales)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/hidrografia_rios_principales/metadata.json"
    title: "Metadatos de Hidrografia:Rios Principales en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/hidrografia_rios_principales/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Rios_Principales"
    alt_label:
      - "Hidrografia:Rios Principales"
      - "geodatosbolivia_umsa_iiag_hidrografia_rios_principales"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_hidrografia_rios_principales/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 908002
      sha256: "8d56bbc6ccec7916b8e78fe2c88e8bd5425d07b122d0291870ed7154ac6ee07b"
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_hidrografia_rios_principales/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1997685
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_hidrografia_rios_principales/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 198684
      sha256: "59066bb1f6b4bfae220305d5168cecb83cbe837e6587b9ae68b459fb81e4f8de"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/umsa_iiag.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/hidrografia_rios_principales/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/hidrografia_rios_principales/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/hidrografia_rios_principales/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.631143, -22.935994, -57.674864, -9.664261]
---

# Rios_Principales

Capa vectorial Hidrografia:Rios Principales de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `Hidrografia:Rios Principales`[^metadata]
- **Fuente:** [Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)](../services/umsa_iiag.md)
- **Ítem Archive.org:** [`geodatosbolivia_umsa_iiag_hidrografia_rios_principales`](https://archive.org/details/geodatosbolivia_umsa_iiag_hidrografia_rios_principales)[^archive]
- **Fecha de archivado:** `2026-06-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 179
- **Extensión WGS84:** `[-69.631143, -22.935994, -57.674864, -9.664261]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/hidrografia_rios_principales/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_hidrografia_rios_principales) (`https://archive.org/details/geodatosbolivia_umsa_iiag_hidrografia_rios_principales`).
[^metadata]: Metadatos de Hidrografia:Rios Principales en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/hidrografia_rios_principales/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/hidrografia_rios_principales/datapackage.json`).
