---
type: "Dataset"
title: "Municipios Camino del Tío - Turismo_ Bolivia 2019"
description: "El mapa muestra los municipios que conforman la ruta turística \"Por los Caminos del Tío\" que fue inaugurado el año 2018, estos municipios son: Machacamarca, Huanuni, Poopó, Pazña, Antequera y El Choro, tienen una gran riqueza arqueológica, turística, histórica. Esta nueva ruta turística se basa en…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_camino_del_tio_2018"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_camino_del_tio_2018)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_camino_del_tio_2018/metadata.json"
    title: "Metadatos de geonode:camino_del_tio_2018 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_camino_del_tio_2018/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Municipios Camino del Tío - Turismo_ Bolivia 2019"
    alt_label:
      - "geonode:camino_del_tio_2018"
      - "geodatosbolivia_presidencia_geobolivia_geonode_camino_del_tio_2018"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_camino_del_tio_2018/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 90226
      sha256: "6584c5411db19d615655a12b983062d7d6fd304f12cec61a5127d0d8475e6fac"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_camino_del_tio_2018/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 180758
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_camino_del_tio_2018/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 58493
      sha256: "07bf90a7a43f0b0ef5f26bbc4f9d02bfbb6216550bc83cf2a375b77ebb772f26"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_camino_del_tio_2018/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_camino_del_tio_2018/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_camino_del_tio_2018/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.344427, -18.791231, -66.528094, -17.972299]
---

# Municipios Camino del Tío - Turismo_ Bolivia 2019

El mapa muestra los municipios que conforman la ruta turística "Por los Caminos del Tío" que fue inaugurado el año 2018, estos municipios son: Machacamarca, Huanuni, Poopó, Pazña, Antequera y El Choro, tienen una gran riqueza arqueológica, turística, histórica. Esta nueva ruta turística se basa en una etnohistoria e historia minera identificadas en sitios arqueológicos precoloniales, coloniales y republicanos. En la zona existe abundante infraestructura para explotar el turismo y lleva el nombre (El Tío) de un personaje mítico de las minas de Bolivia. El circuito turístico "Por los Caminos del Tío" incluye, entre otras atracciones, la visita al Museo de trenes y aventura deportiva en Punpullaya (Machacamarca); la visita al Ingenio Alantaña y las Chimeneas de Fundición, ubicada al ingreso del centro poblado Villa Poopó (Poopó); el avistamiento de la población de Antequera y la visita a las minas coloniales de antaño (Antequera); la visita a las aguas termales medicinales de Pazña; visita al Cerro minero Posokoni, el más rico de la región por sus características estañíferas (Huanuni) y la visita a los Chullpares de Ch"usakeri (Choro). Información obtenida del Ministerio de Culturas y Turismo actualizada a enero del 2019.

## Ficha técnica

- **Capa original:** `geonode:camino_del_tio_2018`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_camino_del_tio_2018`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_camino_del_tio_2018)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-67.344427, -18.791231, -66.528094, -17.972299]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_camino_del_tio_2018/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_camino_del_tio_2018) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_camino_del_tio_2018`).
[^metadata]: Metadatos de geonode:camino_del_tio_2018 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_camino_del_tio_2018/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_camino_del_tio_2018/datapackage.json`).
