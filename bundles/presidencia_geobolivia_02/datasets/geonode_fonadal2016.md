---
type: "Dataset"
title: "fonadal2016"
description: "Capa vectorial geonode:fonadal2016 de GeoBolivia en Presidencia archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_fonadal2016"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_fonadal2016)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fonadal2016/metadata.json"
    title: "Metadatos de geonode:fonadal2016 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fonadal2016/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "fonadal2016"
    alt_label:
      - "geonode:fonadal2016"
      - "geodatosbolivia_presidencia_geobolivia_geonode_fonadal2016"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_fonadal2016/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15985
      sha256: "e37b8faa24bcc3c67996ab5086b6dfeda6121955af7da951e789eca7aa36b4aa"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_fonadal2016/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 60799
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_fonadal2016/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 38867
      sha256: "4e6c3d211091531f06d3f073d37bbc7a58d10647bf90ed646520d398e7c4084a"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fonadal2016/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fonadal2016/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fonadal2016/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.110341, -17.329768, -64.273129, -15.559086]
---

# fonadal2016

Capa vectorial geonode:fonadal2016 de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:fonadal2016`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_fonadal2016`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_fonadal2016)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 103
- **Extensión WGS84:** `[-68.110341, -17.329768, -64.273129, -15.559086]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fonadal2016/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_fonadal2016) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_fonadal2016`).
[^metadata]: Metadatos de geonode:fonadal2016 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fonadal2016/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_fonadal2016/datapackage.json`).
