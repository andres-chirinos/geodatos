---
type: "Dataset"
title: "Area_Tupiza"
description: "Capa vectorial geonode:Area_Tupiza de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_area_tupiza"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_area_tupiza)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_area_tupiza/metadata.json"
    title: "Metadatos de geonode:Area_Tupiza en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_area_tupiza/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Area_Tupiza"
    alt_label:
      - "geonode:Area_Tupiza"
      - "geodatosbolivia_mhe_geoportal_geonode_area_tupiza"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_area_tupiza/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 320312
      sha256: "5bef8154c3ef7959bf7362d759b96593ebf23f6e4167def6b1b26cea548187c2"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_area_tupiza/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2037717
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_area_tupiza/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 285350
      sha256: "2195c03f6bb6a85e9d12d417f15b100063e734a5a5ebf94040b2bd2a394d1fdd"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_area_tupiza/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_area_tupiza/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_area_tupiza/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.276843, -22.07819, -65.22113, -20.40251]
---

# Area_Tupiza

Capa vectorial geonode:Area_Tupiza de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Area_Tupiza`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_area_tupiza`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_area_tupiza)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8402
- **Extensión WGS84:** `[-66.276843, -22.07819, -65.22113, -20.40251]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_area_tupiza/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_area_tupiza) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_area_tupiza`).
[^metadata]: Metadatos de geonode:Area_Tupiza en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_area_tupiza/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_area_tupiza/datapackage.json`).
