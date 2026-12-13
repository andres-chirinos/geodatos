---
type: "Dataset"
title: "Cultivos de Trigo en el norte integrado de Santa Cruz"
description: "El mapa muestra las estimaciones de superficie de cultivos priorizados de trigo en el norte integrado de Santa Cruz a través de un análisis multicriterio, elaborado por el Observatorio Agroambiental y Productivo - OAP."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cultivos_de_trigo_en_el_norte_inte_c432bdfe218a"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_cultivos_de_trigo_en_el_norte_inte_c432bdfe218a)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cultivos_de_trigo_en_el_norte_integrado_de_santa_vqicu/metadata.json"
    title: "Metadatos de infospie:layer_cultivos_de_trigo_en_el_norte_integrado_de_santa__vqicu en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cultivos_de_trigo_en_el_norte_integrado_de_santa_vqicu/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cultivos de Trigo en el norte integrado de Santa Cruz"
    alt_label:
      - "infospie:layer_cultivos_de_trigo_en_el_norte_integrado_de_santa__vqicu"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_cultivos_de_trigo_en_el_norte_inte_c432bdfe218a"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cultivos_de_trigo_en_el_norte_inte_c432bdfe218a/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1446988
      sha256: "ca4b335f17e4a63e38ba17485e5886c608c4217dc93448b1c8203a967f945819"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cultivos_de_trigo_en_el_norte_inte_c432bdfe218a/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3146283
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cultivos_de_trigo_en_el_norte_inte_c432bdfe218a/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 120993
      sha256: "8b1ba0cfc486f68c7492701324e15c77247b7207a381aa2cfd4d7ead151440cf"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cultivos_de_trigo_en_el_norte_integrado_de_santa_vqicu/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cultivos_de_trigo_en_el_norte_integrado_de_santa_vqicu/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cultivos_de_trigo_en_el_norte_integrado_de_santa_vqicu/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.829009, -18.067398, -61.488348, -16.324368]
---

# Cultivos de Trigo en el norte integrado de Santa Cruz

El mapa muestra las estimaciones de superficie de cultivos priorizados de trigo en el norte integrado de Santa Cruz a través de un análisis multicriterio, elaborado por el Observatorio Agroambiental y Productivo - OAP.

## Ficha técnica

- **Capa original:** `infospie:layer_cultivos_de_trigo_en_el_norte_integrado_de_santa__vqicu`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_cultivos_de_trigo_en_el_norte_inte_c432bdfe218a`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cultivos_de_trigo_en_el_norte_inte_c432bdfe218a)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 11
- **Extensión WGS84:** `[-63.829009, -18.067398, -61.488348, -16.324368]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cultivos_de_trigo_en_el_norte_integrado_de_santa_vqicu/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_cultivos_de_trigo_en_el_norte_inte_c432bdfe218a) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cultivos_de_trigo_en_el_norte_inte_c432bdfe218a`).
[^metadata]: Metadatos de infospie:layer_cultivos_de_trigo_en_el_norte_integrado_de_santa__vqicu en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cultivos_de_trigo_en_el_norte_integrado_de_santa_vqicu/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cultivos_de_trigo_en_el_norte_integrado_de_santa_vqicu/datapackage.json`).
