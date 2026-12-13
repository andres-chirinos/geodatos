---
type: "Dataset"
title: "Cobertura de Pavimento del Municipio de Montero - PTDI"
description: "El mapa muestra la distribución geográfica de la cobertura de pavimento en el municipio de Montero, así como la clasificación por tipo de cobertura que presenta, según el PTDI 2021 - 2025."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_pavimento_del_municip_cc8f637b02be"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_pavimento_del_municip_cc8f637b02be)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_pavimento_del_municipio_de_montero_w9t9p/metadata.json"
    title: "Metadatos de infospie:layer_cobertura_de_pavimento_del_municipio_de_montero___w9t9p en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_pavimento_del_municipio_de_montero_w9t9p/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cobertura de Pavimento del Municipio de Montero - PTDI"
    alt_label:
      - "infospie:layer_cobertura_de_pavimento_del_municipio_de_montero___w9t9p"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_pavimento_del_municip_cc8f637b02be"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_pavimento_del_municip_cc8f637b02be/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10128
      sha256: "ce5cb50ab88ba96ec308a5804ce6aeea3c977c560e39d1999b3cc9122c22048d"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_pavimento_del_municip_cc8f637b02be/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 36550
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_pavimento_del_municip_cc8f637b02be/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26549
      sha256: "8793bf1b01453d2be474444a5aea398bc6a4dcb542e4b7ac89b59a75f31d9d70"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_pavimento_del_municipio_de_montero_w9t9p/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_pavimento_del_municipio_de_montero_w9t9p/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_pavimento_del_municipio_de_montero_w9t9p/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.271658, -17.360073, -63.235552, -17.296254]
---

# Cobertura de Pavimento del Municipio de Montero - PTDI

El mapa muestra la distribución geográfica de la cobertura de pavimento en el municipio de Montero, así como la clasificación por tipo de cobertura que presenta, según el PTDI 2021 - 2025.

## Ficha técnica

- **Capa original:** `infospie:layer_cobertura_de_pavimento_del_municipio_de_montero___w9t9p`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_pavimento_del_municip_cc8f637b02be`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_pavimento_del_municip_cc8f637b02be)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 82
- **Extensión WGS84:** `[-63.271658, -17.360073, -63.235552, -17.296254]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_pavimento_del_municipio_de_montero_w9t9p/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_pavimento_del_municip_cc8f637b02be) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cobertura_de_pavimento_del_municip_cc8f637b02be`).
[^metadata]: Metadatos de infospie:layer_cobertura_de_pavimento_del_municipio_de_montero___w9t9p en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_pavimento_del_municipio_de_montero_w9t9p/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cobertura_de_pavimento_del_municipio_de_montero_w9t9p/datapackage.json`).
