---
type: "Dataset"
title: "Servicio de Agua Potable del Municipio de Montero - PTDI"
description: "El mapa muestra el alcance que tiene el servicio de agua potable dentro del municipio de Montero, según el PTDI 2021 - 2025"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_servicio_de_agua_potable_del_munic_b12cc5734919"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_servicio_de_agua_potable_del_munic_b12cc5734919)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_servicio_de_agua_potable_del_municipio_de_montero_p1hy/metadata.json"
    title: "Metadatos de infospie:layer_servicio_de_agua_potable_del_municipio_de_montero_p1hy en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_servicio_de_agua_potable_del_municipio_de_montero_p1hy/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Servicio de Agua Potable del Municipio de Montero - PTDI"
    alt_label:
      - "infospie:layer_servicio_de_agua_potable_del_municipio_de_montero_p1hy"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_servicio_de_agua_potable_del_munic_b12cc5734919"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_servicio_de_agua_potable_del_munic_b12cc5734919/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4437
      sha256: "15c430def95cee611751cfbd5d33d8ae9857fe41e9eb2b93d49aef2da8f8cc93"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_servicio_de_agua_potable_del_munic_b12cc5734919/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2697
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_servicio_de_agua_potable_del_munic_b12cc5734919/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18837
      sha256: "31ff6bdb10ccdcc7a4f03f6b8d99e0a1c779f7d3fda7e9a4a76eaa2472528d68"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_servicio_de_agua_potable_del_municipio_de_montero_p1hy/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_servicio_de_agua_potable_del_municipio_de_montero_p1hy/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_servicio_de_agua_potable_del_municipio_de_montero_p1hy/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.282736, -17.363932, -63.217953, -17.302079]
---

# Servicio de Agua Potable del Municipio de Montero - PTDI

El mapa muestra el alcance que tiene el servicio de agua potable dentro del municipio de Montero, según el PTDI 2021 - 2025

## Ficha técnica

- **Capa original:** `infospie:layer_servicio_de_agua_potable_del_municipio_de_montero_p1hy`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_servicio_de_agua_potable_del_munic_b12cc5734919`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_servicio_de_agua_potable_del_munic_b12cc5734919)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-63.282736, -17.363932, -63.217953, -17.302079]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_servicio_de_agua_potable_del_municipio_de_montero_p1hy/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_servicio_de_agua_potable_del_munic_b12cc5734919) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_servicio_de_agua_potable_del_munic_b12cc5734919`).
[^metadata]: Metadatos de infospie:layer_servicio_de_agua_potable_del_municipio_de_montero_p1hy en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_servicio_de_agua_potable_del_municipio_de_montero_p1hy/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_servicio_de_agua_potable_del_municipio_de_montero_p1hy/datapackage.json`).
