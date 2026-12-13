---
type: "Dataset"
title: "Linea_Tupiza"
description: "Capa vectorial geonode:Linea_Tupiza de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_linea_tupiza"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_linea_tupiza)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_linea_tupiza/metadata.json"
    title: "Metadatos de geonode:Linea_Tupiza en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_linea_tupiza/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Linea_Tupiza"
    alt_label:
      - "geonode:Linea_Tupiza"
      - "geodatosbolivia_mhe_geoportal_geonode_linea_tupiza"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_linea_tupiza/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 181846
      sha256: "2ad22d69649be9e86ba6a764e1bbaedb1231085a78f38d33879734bdbb5629ec"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_linea_tupiza/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1076213
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_linea_tupiza/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 193978
      sha256: "304a756ce84ad9ad6c280e1267dabc40e7faa3d4edc4564fe9740c32b71f8be9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_linea_tupiza/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_linea_tupiza/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_linea_tupiza/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.276843, -22.083718, -65.22179, -21.15862]
---

# Linea_Tupiza

Capa vectorial geonode:Linea_Tupiza de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Linea_Tupiza`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_linea_tupiza`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_linea_tupiza)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4208
- **Extensión WGS84:** `[-66.276843, -22.083718, -65.22179, -21.15862]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_linea_tupiza/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_linea_tupiza) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_linea_tupiza`).
[^metadata]: Metadatos de geonode:Linea_Tupiza en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_linea_tupiza/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_linea_tupiza/datapackage.json`).
