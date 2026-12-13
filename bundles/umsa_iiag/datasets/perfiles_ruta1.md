---
type: "Dataset"
title: "Ruta1"
description: "Capa vectorial Perfiles:Ruta1 de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_umsa_iiag_perfiles_ruta1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_perfiles_ruta1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/perfiles_ruta1/metadata.json"
    title: "Metadatos de Perfiles:Ruta1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/perfiles_ruta1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ruta1"
    alt_label:
      - "Perfiles:Ruta1"
      - "geodatosbolivia_umsa_iiag_perfiles_ruta1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_perfiles_ruta1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 407023
      sha256: "17806e271d3adcea0062eb60ce4d6523a13362786bd7721df428050263092933"
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_perfiles_ruta1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 802120
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_perfiles_ruta1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 50485
      sha256: "9c4d4236e99709d84076d7c013e5fb7a102468d057d87c505653d590cb006cb1"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/perfiles_ruta1/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/perfiles_ruta1/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/perfiles_ruta1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.645711, -17.3986, -66.326038, -16.370135]
---

# Ruta1

Capa vectorial Perfiles:Ruta1 de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `Perfiles:Ruta1`[^metadata]
- **Fuente:** [Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)](../services/umsa_iiag.md)
- **Ítem Archive.org:** [`geodatosbolivia_umsa_iiag_perfiles_ruta1`](https://archive.org/details/geodatosbolivia_umsa_iiag_perfiles_ruta1)[^archive]
- **Fecha de archivado:** `2026-06-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-67.645711, -17.3986, -66.326038, -16.370135]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/perfiles_ruta1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_perfiles_ruta1) (`https://archive.org/details/geodatosbolivia_umsa_iiag_perfiles_ruta1`).
[^metadata]: Metadatos de Perfiles:Ruta1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/perfiles_ruta1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/perfiles_ruta1/datapackage.json`).
