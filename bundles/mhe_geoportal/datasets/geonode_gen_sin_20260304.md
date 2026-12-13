---
type: "Dataset"
title: "gen_sin_20260304"
description: "Capa vectorial geonode:gen_sin_20260304 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_gen_sin_20260304"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_gen_sin_20260304)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_gen_sin_20260304/metadata.json"
    title: "Metadatos de geonode:gen_sin_20260304 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_gen_sin_20260304/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "gen_sin_20260304"
    alt_label:
      - "geonode:gen_sin_20260304"
      - "geodatosbolivia_mhe_geoportal_geonode_gen_sin_20260304"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_gen_sin_20260304/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5985
      sha256: "112e8196ea279933355ace53d906e936f50b01946b2293f495f516a8b9259efd"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_gen_sin_20260304/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 14344
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_gen_sin_20260304/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24448
      sha256: "e7a909370c8cef0368864a84e7811840de03b538039b1b62f94b7deb0bb2b504"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_gen_sin_20260304/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_gen_sin_20260304/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_gen_sin_20260304/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.181144, -21.835192, -62.838045, -14.340558]
---

# gen_sin_20260304

Capa vectorial geonode:gen_sin_20260304 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:gen_sin_20260304`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_gen_sin_20260304`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_gen_sin_20260304)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 47
- **Extensión WGS84:** `[-68.181144, -21.835192, -62.838045, -14.340558]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_gen_sin_20260304/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_gen_sin_20260304) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_gen_sin_20260304`).
[^metadata]: Metadatos de geonode:gen_sin_20260304 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_gen_sin_20260304/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_gen_sin_20260304/datapackage.json`).
