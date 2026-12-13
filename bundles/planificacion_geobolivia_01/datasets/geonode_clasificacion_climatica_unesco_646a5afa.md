---
type: "Dataset"
title: "Clasificación climática de Bolivia (2012)"
description: "Información geoespacial de las características climáticas de Bolivia, de acuerdo al Sistema de clasificación de la UNESCO en función del índice y grado de Aridez, disponibilidad de agua, periodo seco y el tipo de verano de cada región. El análisis se realizó con datos del Servicio Nacional de Meteo…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_clasificacion_climatica_unesco_646a5afa"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_clasificacion_climatica_unesco_646a5afa)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_clasificacion_climatica_unesco_646a5afa/metadata.json"
    title: "Metadatos de geonode:clasificacion_climatica_unesco_646a5afa en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_clasificacion_climatica_unesco_646a5afa/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Clasificación climática de Bolivia (2012)"
    alt_label:
      - "geonode:clasificacion_climatica_unesco_646a5afa"
      - "geodatosbolivia_planificacion_geobolivia_geonode_clasificacion_climatica_unesco_646a5afa"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_clasificacion_climatica_unesco_646a5afa/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 423107
      sha256: "4476f436b5d8456bcc1504a40fa91be33015489516b731f813a64d1152d96d67"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_clasificacion_climatica_unesco_646a5afa/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1064838
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_clasificacion_climatica_unesco_646a5afa/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 132838
      sha256: "49b3155ddde13aef235c08251399aed379a918a134426b3dfcfd2a9b10a34043"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_clasificacion_climatica_unesco_646a5afa/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_clasificacion_climatica_unesco_646a5afa/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_clasificacion_climatica_unesco_646a5afa/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.651537, -22.91797, -57.428363, -9.656503]
---

# Clasificación climática de Bolivia (2012)

Información geoespacial de las características climáticas de Bolivia, de acuerdo al Sistema de clasificación de la UNESCO en función del índice y grado de Aridez, disponibilidad de agua, periodo seco y el tipo de verano de cada región. El análisis se realizó con datos del Servicio Nacional de Meteorología e Hidrología - SENAMHI y AASANA de la serie de datos 1971-2000. El mapa fué publicado en el Atlas de riesgo agropecuario y cambio climático por la Unidad de Contingencia Rural (UCR) a escala 1:5500000 en el año 2012.

## Ficha técnica

- **Capa original:** `geonode:clasificacion_climatica_unesco_646a5afa`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_clasificacion_climatica_unesco_646a5afa`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_clasificacion_climatica_unesco_646a5afa)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 77
- **Extensión WGS84:** `[-69.651537, -22.91797, -57.428363, -9.656503]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_clasificacion_climatica_unesco_646a5afa/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_clasificacion_climatica_unesco_646a5afa) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_clasificacion_climatica_unesco_646a5afa`).
[^metadata]: Metadatos de geonode:clasificacion_climatica_unesco_646a5afa en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_clasificacion_climatica_unesco_646a5afa/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_clasificacion_climatica_unesco_646a5afa/datapackage.json`).
