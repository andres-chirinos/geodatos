---
type: "Dataset"
title: "SistemaTorotoro"
description: "Capa vectorial geonode:SistemaTorotoro de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_sistematorotoro"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_sistematorotoro)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sistematorotoro/metadata.json"
    title: "Metadatos de geonode:SistemaTorotoro en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sistematorotoro/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "SistemaTorotoro"
    alt_label:
      - "geonode:SistemaTorotoro"
      - "geodatosbolivia_mhe_geoportal_geonode_sistematorotoro"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_sistematorotoro/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 69936
      sha256: "8d7d6579767a5f7ac4c1ba21d1b62df5ddb50676bd4662fa2be54f14e634caf5"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_sistematorotoro/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 615116
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_sistematorotoro/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 110369
      sha256: "23f21c5b94649c787de302f40b604e47f4c0ca2318e3dee086b8ae416e236850"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sistematorotoro/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sistematorotoro/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sistematorotoro/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.874, -18.32315, -65.5253, -17.962943]
---

# SistemaTorotoro

Capa vectorial geonode:SistemaTorotoro de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:SistemaTorotoro`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_sistematorotoro`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_sistematorotoro)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2477
- **Extensión WGS84:** `[-65.874, -18.32315, -65.5253, -17.962943]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sistematorotoro/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_sistematorotoro) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_sistematorotoro`).
[^metadata]: Metadatos de geonode:SistemaTorotoro en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sistematorotoro/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_sistematorotoro/datapackage.json`).
