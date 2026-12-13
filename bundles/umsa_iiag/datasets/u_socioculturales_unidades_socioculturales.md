---
type: "Dataset"
title: "usca_final"
description: "Capa vectorial U_socioculturales:Unidades Socioculturales de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_umsa_iiag_u_socioculturales_unidades_socioculturales"
    title: "Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_u_socioculturales_unidades_socioculturales)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/u_socioculturales_unidades_socioculturales/metadata.json"
    title: "Metadatos de U_socioculturales:Unidades Socioculturales en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/u_socioculturales_unidades_socioculturales/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "usca_final"
    alt_label:
      - "U_socioculturales:Unidades Socioculturales"
      - "geodatosbolivia_umsa_iiag_u_socioculturales_unidades_socioculturales"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_u_socioculturales_unidades_socioculturales/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9058664
      sha256: "2ecd7852a8506218ee5b17beeb7a9f2c0841d8fc9fbf54d8109c81a4491bb650"
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_u_socioculturales_unidades_socioculturales/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 32530680
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_u_socioculturales_unidades_socioculturales/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 5163560
      sha256: "fca58391f0f0f35f92a9f06e77a32f91effc062d64c501ab67fb13c1185ffe7c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/u_socioculturales_unidades_socioculturales/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/u_socioculturales_unidades_socioculturales/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/u_socioculturales_unidades_socioculturales/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.642887, -22.903357, -57.454568, -9.66996]
---

# usca_final

Capa vectorial U_socioculturales:Unidades Socioculturales de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `U_socioculturales:Unidades Socioculturales`[^metadata]
- **Fuente:** [Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)](../services/umsa_iiag.md)
- **Ítem Archive.org:** [`geodatosbolivia_umsa_iiag_u_socioculturales_unidades_socioculturales`](https://archive.org/details/geodatosbolivia_umsa_iiag_u_socioculturales_unidades_socioculturales)[^archive]
- **Fecha de archivado:** `2026-06-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14426
- **Extensión WGS84:** `[-69.642887, -22.903357, -57.454568, -9.66996]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/u_socioculturales_unidades_socioculturales/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_u_socioculturales_unidades_socioculturales) (`https://archive.org/details/geodatosbolivia_umsa_iiag_u_socioculturales_unidades_socioculturales`).
[^metadata]: Metadatos de U_socioculturales:Unidades Socioculturales en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/u_socioculturales_unidades_socioculturales/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/u_socioculturales_unidades_socioculturales/datapackage.json`).
