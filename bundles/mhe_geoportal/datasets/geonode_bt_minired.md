---
type: "Dataset"
title: "BT_Minired"
description: "Capa vectorial geonode:BT_Minired de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_bt_minired"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_bt_minired)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bt_minired/metadata.json"
    title: "Metadatos de geonode:BT_Minired en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bt_minired/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "BT_Minired"
    alt_label:
      - "geonode:BT_Minired"
      - "geodatosbolivia_mhe_geoportal_geonode_bt_minired"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_bt_minired/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 189543
      sha256: "19185bcdd7669b827c73c7bdebed20557fc2c876c9118d4ed4f32a59799edfcb"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_bt_minired/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1508861
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_bt_minired/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 88195
      sha256: "9703a6d749f2f5f5edfe1647f1ef302261486f933a65182a1830637a828b2c2d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bt_minired/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bt_minired/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bt_minired/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.087047, -21.977408, -58.793554, -10.054942]
---

# BT_Minired

Capa vectorial geonode:BT_Minired de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:BT_Minired`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_bt_minired`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_bt_minired)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4427
- **Extensión WGS84:** `[-68.087047, -21.977408, -58.793554, -10.054942]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bt_minired/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_bt_minired) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_bt_minired`).
[^metadata]: Metadatos de geonode:BT_Minired en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bt_minired/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_bt_minired/datapackage.json`).
