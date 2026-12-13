---
type: "Dataset"
title: "Capacidad de adaptación al cambio climático en la Cuenca Coroico"
description: "El mapa muestra la Capacidad de adaptación al cambio climático en la Cuenca Coroico. Este mapa muestra la distribución de la capacidad de adaptación en el departamento de La Paz, Bolivia. La capacidad de adaptación se refiere a la habilidad de los municipios para responder y ajustarse a los cambios…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_capacidad_de_adaptacion_al_cambio_feb5c7ca55c7"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_capacidad_de_adaptacion_al_cambio_feb5c7ca55c7)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_capacidad_de_adaptacion_al_cambio_climatico_en_la_mpf0wg/metadata.json"
    title: "Metadatos de infospie:layer_capacidad_de_adaptacion_al_cambio_climatico_en_la_mpf0wg en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_capacidad_de_adaptacion_al_cambio_climatico_en_la_mpf0wg/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Capacidad de adaptación al cambio climático en la Cuenca Coroico"
    alt_label:
      - "infospie:layer_capacidad_de_adaptacion_al_cambio_climatico_en_la_mpf0wg"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_capacidad_de_adaptacion_al_cambio_feb5c7ca55c7"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_capacidad_de_adaptacion_al_cambio_feb5c7ca55c7/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 581595
      sha256: "5c779f3d4d59149b7a1b3da484c297de4e021c83050f6bab38ddd027c56303bd"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_capacidad_de_adaptacion_al_cambio_feb5c7ca55c7/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2102393
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_capacidad_de_adaptacion_al_cambio_feb5c7ca55c7/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 292195
      sha256: "3f3c35f6dbfdcc8b6b88901e46dfde8550411d857ae726a981fba5f9282e6a2f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_capacidad_de_adaptacion_al_cambio_climatico_en_la_mpf0wg/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_capacidad_de_adaptacion_al_cambio_climatico_en_la_mpf0wg/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_capacidad_de_adaptacion_al_cambio_climatico_en_la_mpf0wg/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.538216, -16.420779, -67.22741, -15.100292]
---

# Capacidad de adaptación al cambio climático en la Cuenca Coroico

El mapa muestra la Capacidad de adaptación al cambio climático en la Cuenca Coroico. Este mapa muestra la distribución de la capacidad de adaptación en el departamento de La Paz, Bolivia. La capacidad de adaptación se refiere a la habilidad de los municipios para responder y ajustarse a los cambios o impactos socioeconómicos y ambientales.Las diferentes tonalidades en el mapa indican los niveles de capacidad de adaptación en cada municipio. Las áreas más oscuras representan zonas con mayor capacidad de adaptación, mientras que las áreas más claras indican una menor capacidad.
Por ejemplo, el municipio de La Paz muestra un alto nivel de capacidad de adaptación debido a su infraestructura desarrollada y acceso a recursos, mientras que municipios más rurales como Apolo pueden mostrar niveles más bajos de capacidad de adaptación debido a limitaciones en infraestructura y acceso a servicios

## Ficha técnica

- **Capa original:** `infospie:layer_capacidad_de_adaptacion_al_cambio_climatico_en_la_mpf0wg`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_capacidad_de_adaptacion_al_cambio_feb5c7ca55c7`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_capacidad_de_adaptacion_al_cambio_feb5c7ca55c7)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 168
- **Extensión WGS84:** `[-68.538216, -16.420779, -67.22741, -15.100292]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_capacidad_de_adaptacion_al_cambio_climatico_en_la_mpf0wg/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_capacidad_de_adaptacion_al_cambio_feb5c7ca55c7) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_capacidad_de_adaptacion_al_cambio_feb5c7ca55c7`).
[^metadata]: Metadatos de infospie:layer_capacidad_de_adaptacion_al_cambio_climatico_en_la_mpf0wg en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_capacidad_de_adaptacion_al_cambio_climatico_en_la_mpf0wg/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_capacidad_de_adaptacion_al_cambio_climatico_en_la_mpf0wg/datapackage.json`).
