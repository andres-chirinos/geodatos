---
type: "Dataset"
title: "Sinclinales"
description: "Capa vectorial biofisico:Sinclinales de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_umsa_iiag_biofisico_sinclinales"
    title: "Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_biofisico_sinclinales)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/biofisico_sinclinales/metadata.json"
    title: "Metadatos de biofisico:Sinclinales en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/biofisico_sinclinales/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Sinclinales"
    alt_label:
      - "biofisico:Sinclinales"
      - "geodatosbolivia_umsa_iiag_biofisico_sinclinales"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_biofisico_sinclinales/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 396127
      sha256: "79de5bfb77cca8db4212d1e91e66cea93a09df09c2904f9a4ec8caff4614801b"
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_biofisico_sinclinales/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1046685
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_biofisico_sinclinales/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 144604
      sha256: "4abf99f4ec20007c1b7a0f65280072fb8c63c67747d418ce1e3053daee84e217"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/biofisico_sinclinales/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/biofisico_sinclinales/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/biofisico_sinclinales/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.316539, -22.635143, -57.895308, -13.525727]
---

# Sinclinales

Capa vectorial biofisico:Sinclinales de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `biofisico:Sinclinales`[^metadata]
- **Fuente:** [Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)](../services/umsa_iiag.md)
- **Ítem Archive.org:** [`geodatosbolivia_umsa_iiag_biofisico_sinclinales`](https://archive.org/details/geodatosbolivia_umsa_iiag_biofisico_sinclinales)[^archive]
- **Fecha de archivado:** `2026-06-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1179
- **Extensión WGS84:** `[-69.316539, -22.635143, -57.895308, -13.525727]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/biofisico_sinclinales/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_biofisico_sinclinales) (`https://archive.org/details/geodatosbolivia_umsa_iiag_biofisico_sinclinales`).
[^metadata]: Metadatos de biofisico:Sinclinales en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/biofisico_sinclinales/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/biofisico_sinclinales/datapackage.json`).
