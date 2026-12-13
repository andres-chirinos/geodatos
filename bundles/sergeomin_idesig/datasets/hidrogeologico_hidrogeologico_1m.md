---
type: "Dataset"
title: "hidrogeologico_1M"
description: "Capa vectorial hidrogeologico:hidrogeologico_1M de Catálogo IDESIG de Sergeomin archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "sergeomin_idesig"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_sergeomin_idesig_hidrogeologico_hidrogeologico_1m"
    title: "Ítem archivado en Archive.org (geodatosbolivia_sergeomin_idesig_hidrogeologico_hidrogeologico_1m)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/hidrogeologico_hidrogeologico_1m/metadata.json"
    title: "Metadatos de hidrogeologico:hidrogeologico_1M en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/hidrogeologico_hidrogeologico_1m/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "hidrogeologico_1M"
    alt_label:
      - "hidrogeologico:hidrogeologico_1M"
      - "geodatosbolivia_sergeomin_idesig_hidrogeologico_hidrogeologico_1m"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_sergeomin_idesig_hidrogeologico_hidrogeologico_1m/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9112868
      sha256: "5bef95370772e44f9014f985332db3fcc097025b9b877a3266a070928b062f61"
    - ref: "https://archive.org/download/geodatosbolivia_sergeomin_idesig_hidrogeologico_hidrogeologico_1m/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 31806393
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/hidrogeologico_hidrogeologico_1m/collection.json"
      format: "application/json"
      publisher:
        name: "Catálogo IDESIG de Sergeomin"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/hidrogeologico_hidrogeologico_1m/datapackage.json"
      format: "application/json"
      publisher:
        name: "Catálogo IDESIG de Sergeomin"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/hidrogeologico_hidrogeologico_1m/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.64502, -22.906311, -57.45459, -9.669495]
---

# hidrogeologico_1M

Capa vectorial hidrogeologico:hidrogeologico_1M de Catálogo IDESIG de Sergeomin archivada en Archive.org.

## Ficha técnica

- **Capa original:** `hidrogeologico:hidrogeologico_1M`[^metadata]
- **Fuente:** [Catálogo IDESIG de Sergeomin](../services/sergeomin_idesig.md)
- **Ítem Archive.org:** [`geodatosbolivia_sergeomin_idesig_hidrogeologico_hidrogeologico_1m`](https://archive.org/details/geodatosbolivia_sergeomin_idesig_hidrogeologico_hidrogeologico_1m)[^archive]
- **Fecha de archivado:** `2026-11-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 586
- **Extensión WGS84:** `[-69.64502, -22.906311, -57.45459, -9.669495]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/hidrogeologico_hidrogeologico_1m/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_sergeomin_idesig_hidrogeologico_hidrogeologico_1m) (`https://archive.org/details/geodatosbolivia_sergeomin_idesig_hidrogeologico_hidrogeologico_1m`).
[^metadata]: Metadatos de hidrogeologico:hidrogeologico_1M en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/hidrogeologico_hidrogeologico_1m/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/hidrogeologico_hidrogeologico_1m/datapackage.json`).
