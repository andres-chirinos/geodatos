---
type: "Dataset"
title: "Riesgo de erosión hídrica Cuenca Coroico"
description: "El mapa muestra la amenaza de erosión hídrica en la Cuenca Coroico. Respecto a la erosión hídrica en la cuenca del río Coroico, en función de la cantidad de metros cúbicos de agua por hectárea al año (MU mm/ha/año), las áreas más afectadas por la erosión hídrica están representadas en tonos rojos y…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geoinfo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_erosion_hidrica_cuenca_coroico_1gs3c"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_erosion_hidrica_cuenca_coroico_1gs3c)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_erosion_hidrica_cuenca_coroico_1gs3c/metadata.json"
    title: "Metadatos de infospie:layer_riesgo_de_erosion_hidrica_cuenca_coroico_1gs3c en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_erosion_hidrica_cuenca_coroico_1gs3c/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Riesgo de erosión hídrica Cuenca Coroico"
    alt_label:
      - "infospie:layer_riesgo_de_erosion_hidrica_cuenca_coroico_1gs3c"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_erosion_hidrica_cuenca_coroico_1gs3c"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_erosion_hidrica_cuenca_coroico_1gs3c/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 257215
      sha256: "e463d2c267de9277851af3c03ac8b6a6b13f1ff1bdf2478cbd8029edaabf9b69"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_erosion_hidrica_cuenca_coroico_1gs3c/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 933690
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_erosion_hidrica_cuenca_coroico_1gs3c/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 142950
      sha256: "57bd7dbb9597469e52250ec7e2f908eca5224e242dfc2dd7d07971e394f59f5c"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geoinfo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_erosion_hidrica_cuenca_coroico_1gs3c/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_erosion_hidrica_cuenca_coroico_1gs3c/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_erosion_hidrica_cuenca_coroico_1gs3c/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.538229, -16.420851, -67.227362, -15.102938]
---

# Riesgo de erosión hídrica Cuenca Coroico

El mapa muestra la amenaza de erosión hídrica en la Cuenca Coroico. Respecto a la erosión hídrica en la cuenca del río Coroico, en función de la cantidad de metros cúbicos de agua por hectárea al año (MU mm/ha/año), las áreas más afectadas por la erosión hídrica están representadas en tonos rojos y naranjas, con valores de erosión que van de 3,000 hasta 11,000 MU mm/ha/año, indicando una alta vulnerabilidad a la erosión del suelo, particularmente en zonas de pendientes pronunciadas y con vegetación escasa. Estas áreas se encuentran principalmente en los municipios de Teoponte, Guanay y Caranavi.
Por otro lado, las zonas de menor riesgo de erosión hídrica están representadas en tonos azules y verdes, con valores de erosión que van desde 1,439 hasta 3,000 MU mm/ha/año, lo que indica una menor susceptibilidad a la pérdida de suelo. Estas áreas se encuentran en los municipios de Coroico y Tipuani, en terrenos con características más estables.

## Ficha técnica

- **Capa original:** `infospie:layer_riesgo_de_erosion_hidrica_cuenca_coroico_1gs3c`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_erosion_hidrica_cuenca_coroico_1gs3c`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_erosion_hidrica_cuenca_coroico_1gs3c)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 355
- **Extensión WGS84:** `[-68.538229, -16.420851, -67.227362, -15.102938]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_erosion_hidrica_cuenca_coroico_1gs3c/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_erosion_hidrica_cuenca_coroico_1gs3c) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_erosion_hidrica_cuenca_coroico_1gs3c`).
[^metadata]: Metadatos de infospie:layer_riesgo_de_erosion_hidrica_cuenca_coroico_1gs3c en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_erosion_hidrica_cuenca_coroico_1gs3c/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_erosion_hidrica_cuenca_coroico_1gs3c/datapackage.json`).
