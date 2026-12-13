---
type: "Dataset"
title: "Centros Poblados. OpenStreetMap"
description: "Esta capa obtenida de la plataforma OpenStreetMap, presenta rcentros poblados en sus distintas categorías a nivel nacional."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_gis_osm_places_free_1_05a2ef0c"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_gis_osm_places_free_1_05a2ef0c)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gis_osm_places_free_1_05a2ef0c/metadata.json"
    title: "Metadatos de geonode:gis_osm_places_free_1_05a2ef0c en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gis_osm_places_free_1_05a2ef0c/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Centros Poblados. OpenStreetMap"
    alt_label:
      - "geonode:gis_osm_places_free_1_05a2ef0c"
      - "geodatosbolivia_planificacion_geobolivia_geonode_gis_osm_places_free_1_05a2ef0c"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_gis_osm_places_free_1_05a2ef0c/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1030185
      sha256: "32069b4c29efcc38c8073925922ddeb199d88503d6660315914c1af038f80c0f"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_gis_osm_places_free_1_05a2ef0c/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5200511
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_gis_osm_places_free_1_05a2ef0c/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 428522
      sha256: "2f419e4f9e70e3f7fc57e199c9c610b83df64d0f74e3f057568d2816abf1b235"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gis_osm_places_free_1_05a2ef0c/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gis_osm_places_free_1_05a2ef0c/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gis_osm_places_free_1_05a2ef0c/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.636041, -22.8517, -57.505953, -9.699599]
---

# Centros Poblados. OpenStreetMap

Esta capa obtenida de la plataforma OpenStreetMap, presenta rcentros poblados en sus distintas categorías a nivel nacional.

## Ficha técnica

- **Capa original:** `geonode:gis_osm_places_free_1_05a2ef0c`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_gis_osm_places_free_1_05a2ef0c`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_gis_osm_places_free_1_05a2ef0c)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 18261
- **Extensión WGS84:** `[-69.636041, -22.8517, -57.505953, -9.699599]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gis_osm_places_free_1_05a2ef0c/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_gis_osm_places_free_1_05a2ef0c) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_gis_osm_places_free_1_05a2ef0c`).
[^metadata]: Metadatos de geonode:gis_osm_places_free_1_05a2ef0c en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gis_osm_places_free_1_05a2ef0c/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_gis_osm_places_free_1_05a2ef0c/datapackage.json`).
