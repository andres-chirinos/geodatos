---
type: "Dataset"
title: "MT_Camargo_2016"
description: "Capa vectorial geonode:MT_Camargo_2016 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_mt_camargo_2016"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_mt_camargo_2016)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mt_camargo_2016/metadata.json"
    title: "Metadatos de geonode:MT_Camargo_2016 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mt_camargo_2016/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "MT_Camargo_2016"
    alt_label:
      - "geonode:MT_Camargo_2016"
      - "geodatosbolivia_mhe_geoportal_geonode_mt_camargo_2016"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_mt_camargo_2016/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1153791
      sha256: "a9fdd729c83f13f1d4bcde41bd92d8af6570c8ccf3c4377538362b4b37aab979"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_mt_camargo_2016/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5563443
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_mt_camargo_2016/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 106271
      sha256: "3c34d017c3b5c3f5ac7373a3b1bf4bcdae7ce3f50cadae58cdac6b17a296fcf0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mt_camargo_2016/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mt_camargo_2016/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mt_camargo_2016/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-111.799578, -26.615778, -28.927722, -20.225625]
---

# MT_Camargo_2016

Capa vectorial geonode:MT_Camargo_2016 de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:MT_Camargo_2016`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_mt_camargo_2016`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_mt_camargo_2016)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 10497
- **Extensión WGS84:** `[-111.799578, -26.615778, -28.927722, -20.225625]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mt_camargo_2016/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_mt_camargo_2016) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_mt_camargo_2016`).
[^metadata]: Metadatos de geonode:MT_Camargo_2016 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mt_camargo_2016/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_mt_camargo_2016/datapackage.json`).
