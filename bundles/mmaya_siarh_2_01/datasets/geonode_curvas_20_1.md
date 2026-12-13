---
type: "Dataset"
title: "Plan Director Cuenca Lago Poopó - Curvas de Nivel 20 m"
description: "PDCLP (Plan Director de la Cuenca Lago Poopó). Muestra las curvas de nivel cada 20 metros de la cuenca Lago Poopó, en el marco del Plan Director de la Cuenca del Lago Poopó."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_curvas_20_1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_curvas_20_1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas_20_1/metadata.json"
    title: "Metadatos de geonode:curvas_20_1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas_20_1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Lago Poopó - Curvas de Nivel 20 m"
    alt_label:
      - "geonode:curvas_20_1"
      - "geodatosbolivia_mmaya_siarh_2_geonode_curvas_20_1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_curvas_20_1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 190340051
      sha256: "a028e71fc2df9191a630e9ea159fd2bb120f9bd26ade02912ca30b5dee3f1d03"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_curvas_20_1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 496484174
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_curvas_20_1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 56898658
      sha256: "a0517b1827c7d2aa67506b5e18468632ccfe88fc5b5bfdfd2e3b2af5cbdb0843"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas_20_1/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas_20_1/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas_20_1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.063594, -20.014762, -66.344039, -17.134587]
---

# Plan Director Cuenca Lago Poopó - Curvas de Nivel 20 m

PDCLP (Plan Director de la Cuenca Lago Poopó). Muestra las curvas de nivel cada 20 metros de la cuenca Lago Poopó, en el marco del Plan Director de la Cuenca del Lago Poopó.

## Ficha técnica

- **Capa original:** `geonode:curvas_20_1`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_curvas_20_1`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_curvas_20_1)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 206726
- **Extensión WGS84:** `[-68.063594, -20.014762, -66.344039, -17.134587]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas_20_1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_curvas_20_1) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_curvas_20_1`).
[^metadata]: Metadatos de geonode:curvas_20_1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas_20_1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas_20_1/datapackage.json`).
