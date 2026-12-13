---
type: "Dataset"
title: "Deforestación 2016"
description: "El mapa presenta la superficie en hectáreas (ha) de deforestación en el año 2016, con el fin de realizar un seguimiento y monitoreo de la pérdida de bosque en el territorio nacional."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_deforestacion_2016_65tm6"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_deforestacion_2016_65tm6)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deforestacion_2016_65tm6/metadata.json"
    title: "Metadatos de infospie:layer_deforestacion_2016_65tm6 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deforestacion_2016_65tm6/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Deforestación 2016"
    alt_label:
      - "infospie:layer_deforestacion_2016_65tm6"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_deforestacion_2016_65tm6"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_deforestacion_2016_65tm6/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7560141
      sha256: "a5df01234eeb33915c6bd7ed80eefcfd4bd9ea39df20fcfee7954e9679791c82"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_deforestacion_2016_65tm6/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 90354961
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_deforestacion_2016_65tm6/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 5000241
      sha256: "6fcb046b90a92ad173cf94f6e1aeb64d17b9eff14896db5b7603e808e7f35027"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deforestacion_2016_65tm6/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deforestacion_2016_65tm6/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deforestacion_2016_65tm6/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.548198, -22.770675, -57.647317, -9.685366]
---

# Deforestación 2016

El mapa presenta la superficie en hectáreas (ha) de deforestación en el año 2016, con el fin de realizar un seguimiento y monitoreo de la pérdida de bosque en el territorio nacional.

## Ficha técnica

- **Capa original:** `infospie:layer_deforestacion_2016_65tm6`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_deforestacion_2016_65tm6`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_deforestacion_2016_65tm6)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 121657
- **Extensión WGS84:** `[-69.548198, -22.770675, -57.647317, -9.685366]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deforestacion_2016_65tm6/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_deforestacion_2016_65tm6) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_deforestacion_2016_65tm6`).
[^metadata]: Metadatos de infospie:layer_deforestacion_2016_65tm6 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deforestacion_2016_65tm6/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deforestacion_2016_65tm6/datapackage.json`).
