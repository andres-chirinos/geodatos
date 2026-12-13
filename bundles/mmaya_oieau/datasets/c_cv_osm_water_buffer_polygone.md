---
type: "Dataset"
title: "CV_SW_OSM_water_buffer_polygone"
description: "Capa vectorial c_cv:OSM_water_buffer_polygone de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mmaya_oieau"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_osm_water_buffer_polygone"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_cv_osm_water_buffer_polygone)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_osm_water_buffer_polygone/metadata.json"
    title: "Metadatos de c_cv:OSM_water_buffer_polygone en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_osm_water_buffer_polygone/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-09-10T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "CV_SW_OSM_water_buffer_polygone"
    alt_label:
      - "c_cv:OSM_water_buffer_polygone"
      - "geodatosbolivia_mmaya_oieau_c_cv_osm_water_buffer_polygone"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_osm_water_buffer_polygone/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7774174
      sha256: "542e35e2a913fa2371457d0128a32adbc33ce48e9f5415a86ca2801f26234aff"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_osm_water_buffer_polygone/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 18332086
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_oieau_c_cv_osm_water_buffer_polygone/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 785511
      sha256: "d89348a7a2315d5aace7e70ca7dede67653daf345beeb6493e59245f8e665e59"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mmaya_oieau.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_osm_water_buffer_polygone/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_osm_water_buffer_polygone/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_osm_water_buffer_polygone/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-25.35859, 14.80729, -22.668254, 17.201063]
---

# CV_SW_OSM_water_buffer_polygone

Capa vectorial c_cv:OSM_water_buffer_polygone de Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `c_cv:OSM_water_buffer_polygone`[^metadata]
- **Fuente:** [Sistema para la Gestión Integral de Recursos Hídricos desarrollado por la Oficina Internacional del Agua (OiEau)](../services/mmaya_oieau.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_oieau_c_cv_osm_water_buffer_polygone`](https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_osm_water_buffer_polygone)[^archive]
- **Fecha de archivado:** `2026-09-10`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-25.35859, 14.80729, -22.668254, 17.201063]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_osm_water_buffer_polygone/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_oieau_c_cv_osm_water_buffer_polygone) (`https://archive.org/details/geodatosbolivia_mmaya_oieau_c_cv_osm_water_buffer_polygone`).
[^metadata]: Metadatos de c_cv:OSM_water_buffer_polygone en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_osm_water_buffer_polygone/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_oieau/c_cv_osm_water_buffer_polygone/datapackage.json`).
