---
type: "Dataset"
title: "geomorfologico_1M"
description: "Capa vectorial geomorfologico:geomorfologico_1M de Catálogo IDESIG de Sergeomin archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "sergeomin_idesig"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_sergeomin_idesig_geomorfologico_geomorfologico_1m"
    title: "Ítem archivado en Archive.org (geodatosbolivia_sergeomin_idesig_geomorfologico_geomorfologico_1m)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/geomorfologico_geomorfologico_1m/metadata.json"
    title: "Metadatos de geomorfologico:geomorfologico_1M en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/geomorfologico_geomorfologico_1m/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "geomorfologico_1M"
    alt_label:
      - "geomorfologico:geomorfologico_1M"
      - "geodatosbolivia_sergeomin_idesig_geomorfologico_geomorfologico_1m"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_sergeomin_idesig_geomorfologico_geomorfologico_1m/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11798058
      sha256: "3e4e44035c6072f7da29596ac64502f21de92d7afde26c6e8b34d95a200c9708"
    - ref: "https://archive.org/download/geodatosbolivia_sergeomin_idesig_geomorfologico_geomorfologico_1m/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 39574969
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/geomorfologico_geomorfologico_1m/collection.json"
      format: "application/json"
      publisher:
        name: "Catálogo IDESIG de Sergeomin"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/geomorfologico_geomorfologico_1m/datapackage.json"
      format: "application/json"
      publisher:
        name: "Catálogo IDESIG de Sergeomin"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/geomorfologico_geomorfologico_1m/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645028, -22.916336, -57.454643, -9.669664]
---

# geomorfologico_1M

Capa vectorial geomorfologico:geomorfologico_1M de Catálogo IDESIG de Sergeomin archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geomorfologico:geomorfologico_1M`[^metadata]
- **Fuente:** [Catálogo IDESIG de Sergeomin](../services/sergeomin_idesig.md)
- **Ítem Archive.org:** [`geodatosbolivia_sergeomin_idesig_geomorfologico_geomorfologico_1m`](https://archive.org/details/geodatosbolivia_sergeomin_idesig_geomorfologico_geomorfologico_1m)[^archive]
- **Fecha de archivado:** `2026-11-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2210
- **Extensión WGS84:** `[-69.645028, -22.916336, -57.454643, -9.669664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/geomorfologico_geomorfologico_1m/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_sergeomin_idesig_geomorfologico_geomorfologico_1m) (`https://archive.org/details/geodatosbolivia_sergeomin_idesig_geomorfologico_geomorfologico_1m`).
[^metadata]: Metadatos de geomorfologico:geomorfologico_1M en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/geomorfologico_geomorfologico_1m/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/geomorfologico_geomorfologico_1m/datapackage.json`).
