---
type: "Dataset"
title: "Secundaria"
description: "Capa vectorial base:Secundaria de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_umsa_iiag_base_secundaria"
    title: "Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_base_secundaria)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/base_secundaria/metadata.json"
    title: "Metadatos de base:Secundaria en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/base_secundaria/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Secundaria"
    alt_label:
      - "base:Secundaria"
      - "geodatosbolivia_umsa_iiag_base_secundaria"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_base_secundaria/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 12254513
      sha256: "01eb8b07143af6226fd8f23d79209d7739ca3e1d4f9c6468239455cc9ac668c4"
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_base_secundaria/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 34312245
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_base_secundaria/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3008944
      sha256: "094ef057e65b584cb01c50e2d304e54fc28e0de04d4894342d4b8bceb2a6bc01"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/base_secundaria/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/base_secundaria/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/base_secundaria/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.615435, -22.881554, -57.765684, -9.670199]
---

# Secundaria

Capa vectorial base:Secundaria de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `base:Secundaria`[^metadata]
- **Fuente:** [Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)](../services/umsa_iiag.md)
- **Ítem Archive.org:** [`geodatosbolivia_umsa_iiag_base_secundaria`](https://archive.org/details/geodatosbolivia_umsa_iiag_base_secundaria)[^archive]
- **Fecha de archivado:** `2026-06-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 21581
- **Extensión WGS84:** `[-69.615435, -22.881554, -57.765684, -9.670199]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/base_secundaria/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_base_secundaria) (`https://archive.org/details/geodatosbolivia_umsa_iiag_base_secundaria`).
[^metadata]: Metadatos de base:Secundaria en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/base_secundaria/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/base_secundaria/datapackage.json`).
