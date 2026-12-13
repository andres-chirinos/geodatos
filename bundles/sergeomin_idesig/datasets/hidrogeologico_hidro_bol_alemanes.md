---
type: "Dataset"
title: "HIDRO_BOL_ALEMANES"
description: "Capa vectorial hidrogeologico:HIDRO_BOL_ALEMANES de Catálogo IDESIG de Sergeomin archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "sergeomin_idesig"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_sergeomin_idesig_hidrogeologico_hidro_bol_alemanes"
    title: "Ítem archivado en Archive.org (geodatosbolivia_sergeomin_idesig_hidrogeologico_hidro_bol_alemanes)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/hidrogeologico_hidro_bol_alemanes/metadata.json"
    title: "Metadatos de hidrogeologico:HIDRO_BOL_ALEMANES en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/hidrogeologico_hidro_bol_alemanes/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "HIDRO_BOL_ALEMANES"
    alt_label:
      - "hidrogeologico:HIDRO_BOL_ALEMANES"
      - "geodatosbolivia_sergeomin_idesig_hidrogeologico_hidro_bol_alemanes"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_sergeomin_idesig_hidrogeologico_hidro_bol_alemanes/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 538572
      sha256: "3532f6ae8d115316308cb19382bea623955289b44ebc9b2e85a29876edae3a8f"
    - ref: "https://archive.org/download/geodatosbolivia_sergeomin_idesig_hidrogeologico_hidro_bol_alemanes/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1613350
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/sergeomin_idesig.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/hidrogeologico_hidro_bol_alemanes/collection.json"
      format: "application/json"
      publisher:
        name: "Catálogo IDESIG de Sergeomin"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/hidrogeologico_hidro_bol_alemanes/datapackage.json"
      format: "application/json"
      publisher:
        name: "Catálogo IDESIG de Sergeomin"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/hidrogeologico_hidro_bol_alemanes/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.640508, -22.90803, -57.452092, -9.654608]
---

# HIDRO_BOL_ALEMANES

Capa vectorial hidrogeologico:HIDRO_BOL_ALEMANES de Catálogo IDESIG de Sergeomin archivada en Archive.org.

## Ficha técnica

- **Capa original:** `hidrogeologico:HIDRO_BOL_ALEMANES`[^metadata]
- **Fuente:** [Catálogo IDESIG de Sergeomin](../services/sergeomin_idesig.md)
- **Ítem Archive.org:** [`geodatosbolivia_sergeomin_idesig_hidrogeologico_hidro_bol_alemanes`](https://archive.org/details/geodatosbolivia_sergeomin_idesig_hidrogeologico_hidro_bol_alemanes)[^archive]
- **Fecha de archivado:** `2026-11-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 191
- **Extensión WGS84:** `[-69.640508, -22.90803, -57.452092, -9.654608]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/hidrogeologico_hidro_bol_alemanes/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_sergeomin_idesig_hidrogeologico_hidro_bol_alemanes) (`https://archive.org/details/geodatosbolivia_sergeomin_idesig_hidrogeologico_hidro_bol_alemanes`).
[^metadata]: Metadatos de hidrogeologico:HIDRO_BOL_ALEMANES en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/hidrogeologico_hidro_bol_alemanes/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/hidrogeologico_hidro_bol_alemanes/datapackage.json`).
