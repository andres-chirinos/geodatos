---
type: "Dataset"
title: "Municipios Camino del Tío - Turismo, Bolivia (2019)"
description: "Cobertura de los municipios que conforman la ruta turística \"Por los Caminos del Tío\" que fue inaugurado el año 2018, estos municipios son: Machacamarca, Huanuni, Poopó, Pazña, Antequera y El Choro, tienen una gran riqueza arqueológica, turística, histórica. Esta nueva ruta turística se basa en una…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_camino_del_tio_2018_afe3ed41"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_camino_del_tio_2018_afe3ed41)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_camino_del_tio_2018_afe3ed41/metadata.json"
    title: "Metadatos de geonode:camino_del_tio_2018_afe3ed41 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_camino_del_tio_2018_afe3ed41/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Municipios Camino del Tío - Turismo, Bolivia (2019)"
    alt_label:
      - "geonode:camino_del_tio_2018_afe3ed41"
      - "geodatosbolivia_planificacion_geobolivia_geonode_camino_del_tio_2018_afe3ed41"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_camino_del_tio_2018_afe3ed41/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 66807
      sha256: "5cee69ba1810dfb89fdbcbe47603ad5c8b864de765dcf4f63c3b619fbe50f753"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_camino_del_tio_2018_afe3ed41/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 180836
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_camino_del_tio_2018_afe3ed41/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 58493
      sha256: "07bf90a7a43f0b0ef5f26bbc4f9d02bfbb6216550bc83cf2a375b77ebb772f26"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_camino_del_tio_2018_afe3ed41/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_camino_del_tio_2018_afe3ed41/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_camino_del_tio_2018_afe3ed41/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.344427, -18.791231, -66.528094, -17.972299]
---

# Municipios Camino del Tío - Turismo, Bolivia (2019)

Cobertura de los municipios que conforman la ruta turística "Por los Caminos del Tío" que fue inaugurado el año 2018, estos municipios son: Machacamarca, Huanuni, Poopó, Pazña, Antequera y El Choro, tienen una gran riqueza arqueológica, turística, histórica. Esta nueva ruta turística se basa en una etnohistoria e historia minera identificadas en sitios arqueológicos precoloniales, coloniales y republicanos. En la zona existe abundante infraestructura para explotar el turismo y lleva el nombre (El Tío) de un personaje mítico de las minas de Bolivia. El circuito turístico "Por los Caminos del Tío" incluye, entre otras atracciones, la visita al Museo de trenes y aventura deportiva en Punpullaya (Machacamarca); la visita al Ingenio Alantaña y las Chimeneas de Fundición, ubicada al ingreso del centro poblado Villa Poopó (Poopó); el avistamiento de la población de Antequera y la visita a las minas coloniales de antaño (Antequera); la visita a las aguas termales medicinales de Pazña; visita al Cerro minero Posokoni, el más rico de la región por sus características estañíferas (Huanuni) y la visita a los Chullpares de Ch"usakeri (Choro). Información obtenida del Ministerio de Culturas y Turismo actualizada a enero del 2019.

## Ficha técnica

- **Capa original:** `geonode:camino_del_tio_2018_afe3ed41`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_camino_del_tio_2018_afe3ed41`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_camino_del_tio_2018_afe3ed41)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-67.344427, -18.791231, -66.528094, -17.972299]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_camino_del_tio_2018_afe3ed41/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_camino_del_tio_2018_afe3ed41) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_camino_del_tio_2018_afe3ed41`).
[^metadata]: Metadatos de geonode:camino_del_tio_2018_afe3ed41 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_camino_del_tio_2018_afe3ed41/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_camino_del_tio_2018_afe3ed41/datapackage.json`).
