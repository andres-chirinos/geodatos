---
type: "Dataset"
title: "Amenaza de erosión hídrica en la Cuenca Coroico"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_erosion_hidrica_en_la_c_14bbb615eba7"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_erosion_hidrica_en_la_c_14bbb615eba7)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_erosion_hidrica_en_la_cuenca_coroico_j6x6s/metadata.json"
    title: "Metadatos de infospie:layer_amenaza_de_erosion_hidrica_en_la_cuenca_coroico_j6x6s en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_erosion_hidrica_en_la_cuenca_coroico_j6x6s/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Amenaza de erosión hídrica en la Cuenca Coroico"
    alt_label:
      - "infospie:layer_amenaza_de_erosion_hidrica_en_la_cuenca_coroico_j6x6s"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_erosion_hidrica_en_la_c_14bbb615eba7"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_erosion_hidrica_en_la_c_14bbb615eba7/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 257151
      sha256: "ea0a1d3fab80e05c8e30e42b029c893a674c7ea8188e657d74d77472d2f88b88"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_erosion_hidrica_en_la_c_14bbb615eba7/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 935066
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_erosion_hidrica_en_la_c_14bbb615eba7/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 147007
      sha256: "e04bf827d468a536bb3427454f70b7ea711531f9c7c5267fda1583385a4d3c96"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_erosion_hidrica_en_la_cuenca_coroico_j6x6s/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_erosion_hidrica_en_la_cuenca_coroico_j6x6s/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_erosion_hidrica_en_la_cuenca_coroico_j6x6s/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.538229, -16.420851, -67.227362, -15.102938]
---

# Amenaza de erosión hídrica en la Cuenca Coroico

El mapa muestra la amenaza de erosión hídrica en la Cuenca Coroico. Respecto a la erosión hídrica en la cuenca del río Coroico, en función de la cantidad de metros cúbicos de agua por hectárea al año (MU mm/ha/año), las áreas más afectadas por la erosión hídrica están representadas en tonos rojos y naranjas, con valores de erosión que van de 3,000 hasta 11,000 MU mm/ha/año, indicando una alta vulnerabilidad a la erosión del suelo, particularmente en zonas de pendientes pronunciadas y con vegetación escasa. Estas áreas se encuentran principalmente en los municipios de Teoponte, Guanay y Caranavi.
Por otro lado, las zonas de menor riesgo de erosión hídrica están representadas en tonos azules y verdes, con valores de erosión que van desde 1,439 hasta 3,000 MU mm/ha/año, lo que indica una menor susceptibilidad a la pérdida de suelo. Estas áreas se encuentran en los municipios de Coroico y Tipuani, en terrenos con características más estables.

## Ficha técnica

- **Capa original:** `infospie:layer_amenaza_de_erosion_hidrica_en_la_cuenca_coroico_j6x6s`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_erosion_hidrica_en_la_c_14bbb615eba7`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_erosion_hidrica_en_la_c_14bbb615eba7)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 355
- **Extensión WGS84:** `[-68.538229, -16.420851, -67.227362, -15.102938]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_erosion_hidrica_en_la_cuenca_coroico_j6x6s/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_erosion_hidrica_en_la_c_14bbb615eba7) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_amenaza_de_erosion_hidrica_en_la_c_14bbb615eba7`).
[^metadata]: Metadatos de infospie:layer_amenaza_de_erosion_hidrica_en_la_cuenca_coroico_j6x6s en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_erosion_hidrica_en_la_cuenca_coroico_j6x6s/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_amenaza_de_erosion_hidrica_en_la_cuenca_coroico_j6x6s/datapackage.json`).
