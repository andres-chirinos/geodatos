---
type: "Dataset"
title: "Riesgo de inundación de la cuenca Coroico"
description: "El mapa muestra el Riesgo de la inundación en la Cuenca Coroico. El mapa muestra la evaluación del riesgo de inundaciones en la cuenca del río Coroico, clasificado en cinco niveles: muy bajo, bajo, medio, alto y muy alto. La representación gráfica incluye áreas de acción, límites municipales y pobl…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_inundacion_de_la_cuenca_coroico_li1b6"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_inundacion_de_la_cuenca_coroico_li1b6)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_inundacion_de_la_cuenca_coroico_li1b6/metadata.json"
    title: "Metadatos de infospie:layer_riesgo_de_inundacion_de_la_cuenca_coroico_li1b6 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_inundacion_de_la_cuenca_coroico_li1b6/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-01T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Riesgo de inundación de la cuenca Coroico"
    alt_label:
      - "infospie:layer_riesgo_de_inundacion_de_la_cuenca_coroico_li1b6"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_inundacion_de_la_cuenca_coroico_li1b6"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_inundacion_de_la_cuenca_coroico_li1b6/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 826961
      sha256: "25e733a170972dddf8211cbe5ef7a92618a381d76d21c148ba595b93c61e501f"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_inundacion_de_la_cuenca_coroico_li1b6/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2775036
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_inundacion_de_la_cuenca_coroico_li1b6/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 252810
      sha256: "886dafe5823cf456b2a8708cd2f2a9e3d41da518a710c7ddfa60d9f8492e5334"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_inundacion_de_la_cuenca_coroico_li1b6/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_inundacion_de_la_cuenca_coroico_li1b6/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_inundacion_de_la_cuenca_coroico_li1b6/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.538204, -16.413096, -67.227433, -15.102981]
---

# Riesgo de inundación de la cuenca Coroico

El mapa muestra el Riesgo de la inundación en la Cuenca Coroico. El mapa muestra la evaluación del riesgo de inundaciones en la cuenca del río Coroico, clasificado en cinco niveles: muy bajo, bajo, medio, alto y muy alto. La representación gráfica incluye áreas de acción, límites municipales y poblaciones principales, proporcionando una visión clara de las zonas más vulnerables. En términos generales, los niveles de riesgo alto y muy alto se concentran en las zonas cercanas a cuerpos de agua y áreas más bajas, donde la topografía y la proximidad a ríos aumentan la exposición a inundaciones. Por el contrario, las áreas de riesgo bajo o muy bajo se encuentran en terrenos elevados o con menor influencia directa de cursos de agua.
Entre los municipios con mayor proporción de áreas de riesgo muy alto se destacan Teoponte (78%), Caranavi (38%) y Tipuani (35%), lo que los posiciona como los municipios más críticos en términos de vulnerabilidad a inundaciones. En contraste, los municipios como Guanay (26%) y La Paz (19%) presentan una mayor proporción de áreas de bajo riesgo, lo que sugiere una menor exposición general.

## Ficha técnica

- **Capa original:** `infospie:layer_riesgo_de_inundacion_de_la_cuenca_coroico_li1b6`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_inundacion_de_la_cuenca_coroico_li1b6`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_inundacion_de_la_cuenca_coroico_li1b6)[^archive]
- **Fecha de archivado:** `2026-08-01`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 379
- **Extensión WGS84:** `[-68.538204, -16.413096, -67.227433, -15.102981]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_inundacion_de_la_cuenca_coroico_li1b6/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_inundacion_de_la_cuenca_coroico_li1b6) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_inundacion_de_la_cuenca_coroico_li1b6`).
[^metadata]: Metadatos de infospie:layer_riesgo_de_inundacion_de_la_cuenca_coroico_li1b6 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_inundacion_de_la_cuenca_coroico_li1b6/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_inundacion_de_la_cuenca_coroico_li1b6/datapackage.json`).
