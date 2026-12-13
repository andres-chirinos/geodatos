---
type: "Dataset"
title: "Plan Director Cuenca Lago Poopó - Curvas de Nivel 100m"
description: "PDCLP (Plan Director de la Cuenca Lago Poopó). Muestra las curvas de nivel cada 100 metros de la cuenca Lago Poopó, en el marco del Plan Director de la Cuenca del Lago Poopó."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_curvas_100"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_curvas_100)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas_100/metadata.json"
    title: "Metadatos de geonode:curvas_100 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas_100/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Lago Poopó - Curvas de Nivel 100m"
    alt_label:
      - "geonode:curvas_100"
      - "geodatosbolivia_mmaya_siarh_2_geonode_curvas_100"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_curvas_100/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 30348851
      sha256: "0afd741ce978ae02eba8c554c20de9125e44fa2be87c63e2bca56e72324a5c16"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_curvas_100/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 75917497
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_curvas_100/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 4121984
      sha256: "b932ec1c9e40d62236be820dc4276724245158b53ce2e42ef2055ba96c3963fb"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas_100/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas_100/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas_100/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.060681, -20.005652, -66.346648, -17.141773]
---

# Plan Director Cuenca Lago Poopó - Curvas de Nivel 100m

PDCLP (Plan Director de la Cuenca Lago Poopó). Muestra las curvas de nivel cada 100 metros de la cuenca Lago Poopó, en el marco del Plan Director de la Cuenca del Lago Poopó.

## Ficha técnica

- **Capa original:** `geonode:curvas_100`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_curvas_100`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_curvas_100)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1245
- **Extensión WGS84:** `[-68.060681, -20.005652, -66.346648, -17.141773]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas_100/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_curvas_100) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_curvas_100`).
[^metadata]: Metadatos de geonode:curvas_100 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas_100/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas_100/datapackage.json`).
