---
type: "Dataset"
title: "Plan Director Cuenca Lago Poopó - Poblaciones"
description: "PDCLP (Plan Director de la Cuenca Lago Poopó). Muestra la localización de las poblaciones según los datos del censo nacional de población y vivienda 2012, en el marco del Plan Director de la Cuenca del Lago Poopó."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mmaya_siarh_2"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_poblacion_2012"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_poblacion_2012)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poblacion_2012/metadata.json"
    title: "Metadatos de geonode:poblacion_2012 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poblacion_2012/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Lago Poopó - Poblaciones"
    alt_label:
      - "geonode:poblacion_2012"
      - "geodatosbolivia_mmaya_siarh_2_geonode_poblacion_2012"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_poblacion_2012/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 109579
      sha256: "de74110dd4021fa506c876f3d8b917849484f880e396d429a362c9dad9ccab8c"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_poblacion_2012/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 820040
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_poblacion_2012/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 55164
      sha256: "11753aa2d67940c900e39a3469cd224a9833f08a21626fb91a2c5ae09f57e4dd"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mmaya_siarh_2.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poblacion_2012/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poblacion_2012/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poblacion_2012/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.025196, -19.980769, -66.420939, -17.148444]
---

# Plan Director Cuenca Lago Poopó - Poblaciones

PDCLP (Plan Director de la Cuenca Lago Poopó). Muestra la localización de las poblaciones según los datos del censo nacional de población y vivienda  2012, en el marco del Plan Director de la Cuenca del Lago Poopó.

## Ficha técnica

- **Capa original:** `geonode:poblacion_2012`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_poblacion_2012`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_poblacion_2012)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1205
- **Extensión WGS84:** `[-68.025196, -19.980769, -66.420939, -17.148444]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poblacion_2012/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_poblacion_2012) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_poblacion_2012`).
[^metadata]: Metadatos de geonode:poblacion_2012 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poblacion_2012/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poblacion_2012/datapackage.json`).
