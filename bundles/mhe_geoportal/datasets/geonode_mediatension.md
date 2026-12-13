---
type: "Dataset"
title: "mediatension"
description: "Capa vectorial geonode:mediatension de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_mediatension"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_mediatension)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mediatension/metadata.json"
    title: "Metadatos de geonode:mediatension en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mediatension/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "mediatension"
    alt_label:
      - "geonode:mediatension"
      - "geodatosbolivia_mhe_geoportal_geonode_mediatension"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_mediatension/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2701932
      sha256: "915eefe54a6f57a0fa61fc0b1ea636b39ab6887e016df8def923dbbaaa4f7d80"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_mediatension/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6662995
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_mediatension/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 694035
      sha256: "c892329a30177036ce2265e86f3745a6b6127fc0c19c4d0ad3efdfae2fd66ca2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mediatension/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mediatension/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mediatension/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.708227, -20.887229, -57.700456, -15.173399]
---

# mediatension

Capa vectorial geonode:mediatension de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:mediatension`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_mediatension`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_mediatension)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 203
- **Extensión WGS84:** `[-64.708227, -20.887229, -57.700456, -15.173399]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mediatension/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_mediatension) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_mediatension`).
[^metadata]: Metadatos de geonode:mediatension en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mediatension/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mediatension/datapackage.json`).
