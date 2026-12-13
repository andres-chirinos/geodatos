---
type: "Dataset"
title: "Clientes"
description: "Capa vectorial geonode:Clientes2 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_clientes2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_clientes2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_clientes2/metadata.json"
    title: "Metadatos de geonode:Clientes2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_clientes2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Clientes"
    alt_label:
      - "geonode:Clientes2"
      - "geodatosbolivia_mhe_geoportal_geonode_clientes2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_clientes2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 22980377
      sha256: "621169cf4b5190d6abdf28f8c0d58b510f196229237d96004208eb7040993315"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_clientes2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 122993654
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_clientes2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 4324971
      sha256: "c43f28af3bb0b14556d09402f34dd71ab1cdc1919312a58affb22792bde20f54"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_clientes2/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_clientes2/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_clientes2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.965849, -18.54931, -64.249546, -16.429453]
---

# Clientes

Capa vectorial geonode:Clientes2 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Clientes2`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_clientes2`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_clientes2)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 568527
- **Extensión WGS84:** `[-66.965849, -18.54931, -64.249546, -16.429453]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_clientes2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_clientes2) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_clientes2`).
[^metadata]: Metadatos de geonode:Clientes2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_clientes2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_clientes2/datapackage.json`).
