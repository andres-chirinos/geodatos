---
type: "Dataset"
title: "Riesgo de Inundación en el Municipio de Montero - PTDI"
description: "El presente mapa muestra las zonas afectadas por inundaciones en el municipio de Montero, según el PTDI 2021 - 2025."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_inundacion_en_el_municip_e6b870b1bc2f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_inundacion_en_el_municip_e6b870b1bc2f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_inundacion_en_el_municipio_de_montero_1s5k8i/metadata.json"
    title: "Metadatos de infospie:layer_riesgo_de_inundacion_en_el_municipio_de_montero___1s5k8i en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_inundacion_en_el_municipio_de_montero_1s5k8i/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Riesgo de Inundación en el Municipio de Montero - PTDI"
    alt_label:
      - "infospie:layer_riesgo_de_inundacion_en_el_municipio_de_montero___1s5k8i"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_inundacion_en_el_municip_e6b870b1bc2f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_inundacion_en_el_municip_e6b870b1bc2f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7536
      sha256: "a6d00f4716c9830f7a4903cf858e00af21278863bfcca314207631988c7f7f96"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_inundacion_en_el_municip_e6b870b1bc2f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 13552
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_inundacion_en_el_municip_e6b870b1bc2f/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 27928
      sha256: "209811248478e3126eb7572593b1ae433bfbe62d8778f871b66b7c392365fd4b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_inundacion_en_el_municipio_de_montero_1s5k8i/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_inundacion_en_el_municipio_de_montero_1s5k8i/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_inundacion_en_el_municipio_de_montero_1s5k8i/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.33557, -17.426975, -63.233241, -17.255598]
---

# Riesgo de Inundación en el Municipio de Montero - PTDI

El presente mapa muestra las zonas afectadas por inundaciones en el municipio de Montero, según el PTDI 2021 - 2025.

## Ficha técnica

- **Capa original:** `infospie:layer_riesgo_de_inundacion_en_el_municipio_de_montero___1s5k8i`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_inundacion_en_el_municip_e6b870b1bc2f`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_inundacion_en_el_municip_e6b870b1bc2f)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-63.33557, -17.426975, -63.233241, -17.255598]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_inundacion_en_el_municipio_de_montero_1s5k8i/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_inundacion_en_el_municip_e6b870b1bc2f) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_riesgo_de_inundacion_en_el_municip_e6b870b1bc2f`).
[^metadata]: Metadatos de infospie:layer_riesgo_de_inundacion_en_el_municipio_de_montero___1s5k8i en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_inundacion_en_el_municipio_de_montero_1s5k8i/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_riesgo_de_inundacion_en_el_municipio_de_montero_1s5k8i/datapackage.json`).
