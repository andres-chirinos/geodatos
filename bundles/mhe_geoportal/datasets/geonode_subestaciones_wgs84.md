---
type: "Dataset"
title: "subestaciones_WGS84"
description: "Capa vectorial geonode:subestaciones_WGS84 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_subestaciones_wgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_subestaciones_wgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_subestaciones_wgs84/metadata.json"
    title: "Metadatos de geonode:subestaciones_WGS84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_subestaciones_wgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "subestaciones_WGS84"
    alt_label:
      - "geonode:subestaciones_WGS84"
      - "geodatosbolivia_mhe_geoportal_geonode_subestaciones_wgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_subestaciones_wgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4890
      sha256: "b2600b8c30598388d5423823838522f8be41a2657027efe42e98d5affbd527f7"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_subestaciones_wgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 14110
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_subestaciones_wgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19301
      sha256: "b867a6a3863905cde0b8224e9fe952175c1e8c574373d97b39a0d7563eca2f8e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_subestaciones_wgs84/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_subestaciones_wgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_subestaciones_wgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.293312, -17.7319, -64.525625, -16.998414]
---

# subestaciones_WGS84

Capa vectorial geonode:subestaciones_WGS84 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:subestaciones_WGS84`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_subestaciones_wgs84`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_subestaciones_wgs84)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 57
- **Extensión WGS84:** `[-66.293312, -17.7319, -64.525625, -16.998414]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_subestaciones_wgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_subestaciones_wgs84) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_subestaciones_wgs84`).
[^metadata]: Metadatos de geonode:subestaciones_WGS84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_subestaciones_wgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_subestaciones_wgs84/datapackage.json`).
