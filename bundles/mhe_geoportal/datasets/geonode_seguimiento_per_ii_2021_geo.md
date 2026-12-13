---
type: "Dataset"
title: "Seguimiento_PER_II_2021_Geo"
description: "Capa vectorial geonode:Seguimiento_PER_II_2021_Geo de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_seguimiento_per_ii_2021_geo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_seguimiento_per_ii_2021_geo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_seguimiento_per_ii_2021_geo/metadata.json"
    title: "Metadatos de geonode:Seguimiento_PER_II_2021_Geo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_seguimiento_per_ii_2021_geo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-12T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Seguimiento_PER_II_2021_Geo"
    alt_label:
      - "geonode:Seguimiento_PER_II_2021_Geo"
      - "geodatosbolivia_mhe_geoportal_geonode_seguimiento_per_ii_2021_geo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_seguimiento_per_ii_2021_geo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 982663
      sha256: "2ac836144fb238bbf6b869cdb1512ac15f25485cf290b897813b7b8e549a21b7"
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_seguimiento_per_ii_2021_geo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2518055
    - ref: "https://archive.org/download/geodatosbolivia_mhe_geoportal_geonode_seguimiento_per_ii_2021_geo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 61179
      sha256: "6589ddd2bb3d72df4820b0ea37be52d97807cb255de1f0425c4cfcbb6d940306"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_seguimiento_per_ii_2021_geo/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_seguimiento_per_ii_2021_geo/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Viceministerio de Electricidad y Energías Renovables"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_seguimiento_per_ii_2021_geo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.956588, -82.75384, -49.74556, 56.465205]
---

# Seguimiento_PER_II_2021_Geo

Capa vectorial geonode:Seguimiento_PER_II_2021_Geo de Geoportal del Viceministerio de Electricidad y Energías Renovables archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:Seguimiento_PER_II_2021_Geo`[^metadata]
- **Fuente:** [Geoportal del Viceministerio de Electricidad y Energías Renovables](../services/mhe_geoportal.md)
- **Ítem Archive.org:** [`geodatosbolivia_mhe_geoportal_geonode_seguimiento_per_ii_2021_geo`](https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_seguimiento_per_ii_2021_geo)[^archive]
- **Fecha de archivado:** `2026-04-12`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 31
- **Extensión WGS84:** `[-68.956588, -82.75384, -49.74556, 56.465205]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_seguimiento_per_ii_2021_geo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mhe_geoportal_geonode_seguimiento_per_ii_2021_geo) (`https://archive.org/details/geodatosbolivia_mhe_geoportal_geonode_seguimiento_per_ii_2021_geo`).
[^metadata]: Metadatos de geonode:Seguimiento_PER_II_2021_Geo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_seguimiento_per_ii_2021_geo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mhe_geoportal/geonode_seguimiento_per_ii_2021_geo/datapackage.json`).
