---
type: "Dataset"
title: "Plan Director Cuenca Lago Poopó - Geología Estructural, Bolivia"
description: "Información geoespacial de las estructuras geológicas en la Cuenca del Lago Poopó: Fallas, Anticlinales y Sinclinales, dato del Viceministerio de Recursos Hídricos y Riego a septiembre 2016."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_geologia_estructural_31982067"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_geologia_estructural_31982067)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cpoopo_geologia_estructural_31982067/metadata.json"
    title: "Metadatos de geonode:cpoopo_geologia_estructural_31982067 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cpoopo_geologia_estructural_31982067/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Lago Poopó - Geología Estructural, Bolivia"
    alt_label:
      - "geonode:cpoopo_geologia_estructural_31982067"
      - "geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_geologia_estructural_31982067"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_geologia_estructural_31982067/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 84964
      sha256: "e33186ebf24cb9fe4019b2a689f530335cab0b88b1a89f72b1990e25856e4f6e"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_geologia_estructural_31982067/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 490172
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_geologia_estructural_31982067/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 80324
      sha256: "a73fe36ee7603feb63aaae3c9f0603470bc27881f12cd6c20654870cf4192385"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cpoopo_geologia_estructural_31982067/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cpoopo_geologia_estructural_31982067/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cpoopo_geologia_estructural_31982067/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.992329, -20.005672, -66.357283, -17.144669]
---

# Plan Director Cuenca Lago Poopó - Geología Estructural, Bolivia

Información geoespacial de las estructuras geológicas en la Cuenca del Lago Poopó: Fallas, Anticlinales y Sinclinales, dato del Viceministerio de Recursos Hídricos y Riego a septiembre 2016.

## Ficha técnica

- **Capa original:** `geonode:cpoopo_geologia_estructural_31982067`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_geologia_estructural_31982067`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_geologia_estructural_31982067)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 590
- **Extensión WGS84:** `[-67.992329, -20.005672, -66.357283, -17.144669]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cpoopo_geologia_estructural_31982067/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_geologia_estructural_31982067) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_geologia_estructural_31982067`).
[^metadata]: Metadatos de geonode:cpoopo_geologia_estructural_31982067 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cpoopo_geologia_estructural_31982067/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cpoopo_geologia_estructural_31982067/datapackage.json`).
