---
type: "Dataset"
title: "GUARACACHI_MT_2018"
description: "Capa vectorial geonode:GUARACACHI_MT_2018 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_guaracachi_mt_2018"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_guaracachi_mt_2018)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_guaracachi_mt_2018/metadata.json"
    title: "Metadatos de geonode:GUARACACHI_MT_2018 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_guaracachi_mt_2018/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "GUARACACHI_MT_2018"
    alt_label:
      - "geonode:GUARACACHI_MT_2018"
      - "geodatosbolivia_mhe_geoportal_geonode_guaracachi_mt_2018"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_guaracachi_mt_2018/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15946
      sha256: "12042b53057df89d9ed10800b9cde6afec463a82270b70446bbe126da0434282"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_guaracachi_mt_2018/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 39919
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_guaracachi_mt_2018/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24674
      sha256: "faf5afebc8503d757124eeaff0981120d4bbe112b47d88947e5cfd67a9529e33"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_guaracachi_mt_2018/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_guaracachi_mt_2018/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_guaracachi_mt_2018/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-59.45338, -16.769025, -58.317945, -16.282483]
---

# GUARACACHI_MT_2018

Capa vectorial geonode:GUARACACHI_MT_2018 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:GUARACACHI_MT_2018`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_guaracachi_mt_2018`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_guaracachi_mt_2018)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 71
- **Extensión WGS84:** `[-59.45338, -16.769025, -58.317945, -16.282483]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_guaracachi_mt_2018/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_guaracachi_mt_2018) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_guaracachi_mt_2018`).
[^metadata]: Metadatos de geonode:GUARACACHI_MT_2018 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_guaracachi_mt_2018/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_guaracachi_mt_2018/datapackage.json`).
