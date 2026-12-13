---
type: "Dataset"
title: "Valores de Conservación en Áreas Protegidas y Ecosistemas Estratégicos"
description: "El mapa presenta información desarrollada por el Museo Nacional de Historia Natural en colaboración con la Wildlife Conservation Society, bajo la orientación estratégica de la Dirección General de Biodiversidad. Este mapa a escala nacional clasifica las áreas del país según su valor para la conserv…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_valores_de_conservacion_en_areas_p_1390be416f98"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_valores_de_conservacion_en_areas_p_1390be416f98)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_valores_de_conservacion_en_areas_protegidas_y_eco_y8co6h/metadata.json"
    title: "Metadatos de infospie:layer_valores_de_conservacion_en_areas_protegidas_y_eco_y8co6h en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_valores_de_conservacion_en_areas_protegidas_y_eco_y8co6h/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Valores de Conservación en Áreas Protegidas y Ecosistemas Estratégicos"
    alt_label:
      - "infospie:layer_valores_de_conservacion_en_areas_protegidas_y_eco_y8co6h"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_valores_de_conservacion_en_areas_p_1390be416f98"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_valores_de_conservacion_en_areas_p_1390be416f98/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 26153685
      sha256: "70c93faa425ea4a1168295f55ae89154bcc8d77ad3f2fa174fa9f9a9c30b393b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_valores_de_conservacion_en_areas_p_1390be416f98/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 142192725
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_valores_de_conservacion_en_areas_p_1390be416f98/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17923097
      sha256: "c33adb48d014c18f592319d4d6f806fa432e8b2e35f21c5d18ba83687e2f61f0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_valores_de_conservacion_en_areas_protegidas_y_eco_y8co6h/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_valores_de_conservacion_en_areas_protegidas_y_eco_y8co6h/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_valores_de_conservacion_en_areas_protegidas_y_eco_y8co6h/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644412, -22.898048, -57.454434, -9.669633]
---

# Valores de Conservación en Áreas Protegidas y Ecosistemas Estratégicos

El mapa presenta información desarrollada por el Museo Nacional de Historia Natural en colaboración con la Wildlife Conservation Society, bajo la orientación estratégica de la Dirección General de Biodiversidad. Este mapa a escala nacional clasifica las áreas del país según su valor para la conservación de la biodiversidad, tomando en cuenta funciones ambientales, representatividad de ecosistemas, conectividad y riqueza de especies. Estos valores son posteriormente cruzados con las presiones existentes para identificar las zonas que se encuentran en mejor estado de conservación.

## Ficha técnica

- **Capa original:** `infospie:layer_valores_de_conservacion_en_areas_protegidas_y_eco_y8co6h`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_valores_de_conservacion_en_areas_p_1390be416f98`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_valores_de_conservacion_en_areas_p_1390be416f98)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2729
- **Extensión WGS84:** `[-69.644412, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_valores_de_conservacion_en_areas_protegidas_y_eco_y8co6h/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_valores_de_conservacion_en_areas_p_1390be416f98) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_valores_de_conservacion_en_areas_p_1390be416f98`).
[^metadata]: Metadatos de infospie:layer_valores_de_conservacion_en_areas_protegidas_y_eco_y8co6h en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_valores_de_conservacion_en_areas_protegidas_y_eco_y8co6h/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_valores_de_conservacion_en_areas_protegidas_y_eco_y8co6h/datapackage.json`).
