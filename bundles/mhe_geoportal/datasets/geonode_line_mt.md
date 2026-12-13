---
type: "Dataset"
title: "Line_MT"
description: "Capa vectorial geonode:Line_MT de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mhe_geoportal"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_line_mt"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_line_mt)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_line_mt/metadata.json"
    title: "Metadatos de geonode:Line_MT en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_line_mt/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Line_MT"
    alt_label:
      - "geonode:Line_MT"
      - "geodatosbolivia_mhe_geoportal_geonode_line_mt"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_line_mt/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4259722
      sha256: "8f38dce37cbfd095755b91cd0a067036d6b2cb53678e9a295a6b65991f141bbe"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_line_mt/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 48855632
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_line_mt/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 551482
      sha256: "0c9b7afb2db33f5f6fd1e5042244be6155d28cb57c372252080b918760295cb1"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mhe_geoportal.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_line_mt/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_line_mt/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_line_mt/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.040685, -19.857005, -66.224836, -16.553507]
---

# Line_MT

Capa vectorial geonode:Line_MT de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Line_MT`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_line_mt`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_line_mt)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 43978
- **Extensión WGS84:** `[-69.040685, -19.857005, -66.224836, -16.553507]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_line_mt/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_line_mt) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_line_mt`).
[^metadata]: Metadatos de geonode:Line_MT en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_line_mt/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_line_mt/datapackage.json`).
