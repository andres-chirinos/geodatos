---
type: "Dataset"
title: "Ruta2"
description: "Capa vectorial Perfiles:Ruta2 de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_umsa_iiag_perfiles_ruta2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_perfiles_ruta2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/perfiles_ruta2/metadata.json"
    title: "Metadatos de Perfiles:Ruta2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/perfiles_ruta2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ruta2"
    alt_label:
      - "Perfiles:Ruta2"
      - "geodatosbolivia_umsa_iiag_perfiles_ruta2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_perfiles_ruta2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 399799
      sha256: "61bac5d2de754dccef68d7b9f75852a7495aa5a5767b8a5575fba73e7bc92cef"
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_perfiles_ruta2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 782950
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_perfiles_ruta2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 37115
      sha256: "5c6128c507a0fa0d5364a3d699d4299885f2b51b48397ad62a2af0465e74a0f6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/perfiles_ruta2/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/perfiles_ruta2/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/perfiles_ruta2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.856547, -18.196551, -63.274076, -17.454631]
---

# Ruta2

Capa vectorial Perfiles:Ruta2 de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `Perfiles:Ruta2`[^metadata]
- **Fuente:** [Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)](../services/umsa_iiag.md)
- **Ítem Archive.org:** [`geodatosbolivia_umsa_iiag_perfiles_ruta2`](https://archive.org/details/geodatosbolivia_umsa_iiag_perfiles_ruta2)[^archive]
- **Fecha de archivado:** `2026-06-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.856547, -18.196551, -63.274076, -17.454631]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/perfiles_ruta2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_perfiles_ruta2) (`https://archive.org/details/geodatosbolivia_umsa_iiag_perfiles_ruta2`).
[^metadata]: Metadatos de Perfiles:Ruta2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/perfiles_ruta2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/perfiles_ruta2/datapackage.json`).
