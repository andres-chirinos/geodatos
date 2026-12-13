---
type: "Dataset"
title: "Ruta3"
description: "Capa vectorial Perfiles:Ruta3 de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_umsa_iiag_perfiles_ruta3"
    title: "Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_perfiles_ruta3)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/perfiles_ruta3/metadata.json"
    title: "Metadatos de Perfiles:Ruta3 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/perfiles_ruta3/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ruta3"
    alt_label:
      - "Perfiles:Ruta3"
      - "geodatosbolivia_umsa_iiag_perfiles_ruta3"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_perfiles_ruta3/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 536883
      sha256: "c41f31a43b51b2d58d95415b05d6c50b71e42f820b6485806aabb881c58718a0"
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_perfiles_ruta3/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1064730
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_perfiles_ruta3/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 43161
      sha256: "c3f7ab95d8f7ee05005d81cd98428d50a5c29890d877ed7c899748d26ed7d865"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/perfiles_ruta3/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/perfiles_ruta3/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/perfiles_ruta3/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.538567, -20.56326, -62.266357, -18.795261]
---

# Ruta3

Capa vectorial Perfiles:Ruta3 de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `Perfiles:Ruta3`[^metadata]
- **Fuente:** [Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)](../services/umsa_iiag.md)
- **Ítem Archive.org:** [`geodatosbolivia_umsa_iiag_perfiles_ruta3`](https://archive.org/details/geodatosbolivia_umsa_iiag_perfiles_ruta3)[^archive]
- **Fecha de archivado:** `2026-06-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.538567, -20.56326, -62.266357, -18.795261]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/perfiles_ruta3/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_perfiles_ruta3) (`https://archive.org/details/geodatosbolivia_umsa_iiag_perfiles_ruta3`).
[^metadata]: Metadatos de Perfiles:Ruta3 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/perfiles_ruta3/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/perfiles_ruta3/datapackage.json`).
