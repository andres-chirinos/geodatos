---
type: "Dataset"
title: "puestos_WGS84"
description: "Capa vectorial geonode:puestos_WGS84 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_puestos_wgs84"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_puestos_wgs84)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_puestos_wgs84/metadata.json"
    title: "Metadatos de geonode:puestos_WGS84 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_puestos_wgs84/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "puestos_WGS84"
    alt_label:
      - "geonode:puestos_WGS84"
      - "geodatosbolivia_mhe_geoportal_geonode_puestos_wgs84"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_puestos_wgs84/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 652749
      sha256: "08a2763dfdd5ad9c21235d84d384d1614179db59efb83ac808600d8eec39694c"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_puestos_wgs84/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3157207
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_puestos_wgs84/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 271849
      sha256: "b159b92f63d786256eda32ad8e26c530fe0980b60628063fb81d425d9279f960"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_puestos_wgs84/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_puestos_wgs84/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_puestos_wgs84/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.963633, -18.543113, -64.253165, -16.432564]
---

# puestos_WGS84

Capa vectorial geonode:puestos_WGS84 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:puestos_WGS84`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_puestos_wgs84`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_puestos_wgs84)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 13183
- **Extensión WGS84:** `[-66.963633, -18.543113, -64.253165, -16.432564]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_puestos_wgs84/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_puestos_wgs84) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_puestos_wgs84`).
[^metadata]: Metadatos de geonode:puestos_WGS84 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_puestos_wgs84/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_puestos_wgs84/datapackage.json`).
