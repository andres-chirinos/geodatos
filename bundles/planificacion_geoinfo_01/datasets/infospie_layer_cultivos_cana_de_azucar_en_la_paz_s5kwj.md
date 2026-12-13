---
type: "Dataset"
title: "Cultivos caña de azúcar en La Paz"
description: "El mapa muestra las estimaciones de superficie de cultivos priorizados de caña de azúcar de La Paz a través de un análisis multicriterio, elaborado por el Observatorio Agroambiental y Productivo - OAP"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cultivos_cana_de_azucar_en_la_paz_s5kwj"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_cultivos_cana_de_azucar_en_la_paz_s5kwj)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cultivos_cana_de_azucar_en_la_paz_s5kwj/metadata.json"
    title: "Metadatos de infospie:layer_cultivos_cana_de_azucar_en_la_paz_s5kwj en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cultivos_cana_de_azucar_en_la_paz_s5kwj/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cultivos caña de azúcar en La Paz"
    alt_label:
      - "infospie:layer_cultivos_cana_de_azucar_en_la_paz_s5kwj"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_cultivos_cana_de_azucar_en_la_paz_s5kwj"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cultivos_cana_de_azucar_en_la_paz_s5kwj/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 37602
      sha256: "9b7f919ca3571809a5245bfa17c8e4876ab8756bea543bcc81ccfc4ae9d021b7"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cultivos_cana_de_azucar_en_la_paz_s5kwj/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 93179
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cultivos_cana_de_azucar_en_la_paz_s5kwj/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 52710
      sha256: "4d5ee4156dd6a5322de7a6655556d5ec5c1ebac234d483c802f6bcd2842f51f9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cultivos_cana_de_azucar_en_la_paz_s5kwj/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cultivos_cana_de_azucar_en_la_paz_s5kwj/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cultivos_cana_de_azucar_en_la_paz_s5kwj/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.785507, -14.425625, -67.549679, -14.180997]
---

# Cultivos caña de azúcar en La Paz

El mapa muestra las estimaciones de superficie de cultivos priorizados de caña de azúcar de La Paz  a través de un análisis multicriterio, elaborado por el Observatorio Agroambiental y Productivo - OAP

## Ficha técnica

- **Capa original:** `infospie:layer_cultivos_cana_de_azucar_en_la_paz_s5kwj`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_cultivos_cana_de_azucar_en_la_paz_s5kwj`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cultivos_cana_de_azucar_en_la_paz_s5kwj)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-67.785507, -14.425625, -67.549679, -14.180997]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cultivos_cana_de_azucar_en_la_paz_s5kwj/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_cultivos_cana_de_azucar_en_la_paz_s5kwj) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cultivos_cana_de_azucar_en_la_paz_s5kwj`).
[^metadata]: Metadatos de infospie:layer_cultivos_cana_de_azucar_en_la_paz_s5kwj en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cultivos_cana_de_azucar_en_la_paz_s5kwj/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cultivos_cana_de_azucar_en_la_paz_s5kwj/datapackage.json`).
