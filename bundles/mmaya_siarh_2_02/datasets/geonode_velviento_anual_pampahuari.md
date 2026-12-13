---
type: "Dataset"
title: "Plan Director Cuenca Río Pampa Huari – Velocidad Media de los Vientos"
description: "PDCRPH (Plan Director de la Cuenca Rio Pampa Huari) Describe las variaciones meteorológicas de la velocidad media de los vientos en la cuenca del rio pampa Huari, elaborado en base a datos disponibles de SENAMHI 2017."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_velviento_anual_pampahuari"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_velviento_anual_pampahuari)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_velviento_anual_pampahuari/metadata.json"
    title: "Metadatos de geonode:velviento_anual_pampahuari en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_velviento_anual_pampahuari/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pampa Huari – Velocidad Media de los Vientos"
    alt_label:
      - "geonode:velviento_anual_pampahuari"
      - "geodatosbolivia_mmaya_siarh_2_geonode_velviento_anual_pampahuari"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_velviento_anual_pampahuari/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 21505
      sha256: "0056cb34658a2e43030da7b769221f75fd2d088f0eb70791d637c6987b9e8333"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_velviento_anual_pampahuari/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 67625
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_velviento_anual_pampahuari/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 44555
      sha256: "12d468c160bea135f731fc537b4becd2282a6350b34882e300f9ace0df79cbdc"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_velviento_anual_pampahuari/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_velviento_anual_pampahuari/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_velviento_anual_pampahuari/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.187828, -19.734643, -65.63884, -19.294209]
---

# Plan Director Cuenca Río Pampa Huari – Velocidad Media de los Vientos

PDCRPH (Plan Director de la Cuenca Rio Pampa Huari) Describe las variaciones meteorológicas de la velocidad media de los vientos en la cuenca del rio pampa Huari, elaborado en base a datos disponibles de SENAMHI 2017.

## Ficha técnica

- **Capa original:** `geonode:velviento_anual_pampahuari`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_velviento_anual_pampahuari`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_velviento_anual_pampahuari)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 18
- **Extensión WGS84:** `[-66.187828, -19.734643, -65.63884, -19.294209]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_velviento_anual_pampahuari/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_velviento_anual_pampahuari) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_velviento_anual_pampahuari`).
[^metadata]: Metadatos de geonode:velviento_anual_pampahuari en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_velviento_anual_pampahuari/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_velviento_anual_pampahuari/datapackage.json`).
