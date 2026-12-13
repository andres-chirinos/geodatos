---
type: "Dataset"
title: "Áreas Verdes y de Preservación Ecológica del Municipio de Montero - PTDI"
description: "El mapa presenta las áreas verdes del sector urbano y la zona de preservación ecológica del municipio de Montero, según el PTDI 2021 - 2025."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_verdes_y_de_preservaci_ulrg7"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_verdes_y_de_preservaci_ulrg7)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_verdes_y_de_preservaci_ulrg7/metadata.json"
    title: "Metadatos de infospie:layer_areas_verdes_y_de_preservaci_ulrg7 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_verdes_y_de_preservaci_ulrg7/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Áreas Verdes y de Preservación Ecológica del Municipio de Montero - PTDI"
    alt_label:
      - "infospie:layer_areas_verdes_y_de_preservaci_ulrg7"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_verdes_y_de_preservaci_ulrg7"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_verdes_y_de_preservaci_ulrg7/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 63566
      sha256: "ae9ef61b7656f554e18bf98877cee20cff7ff99dec70daa4d49d0681b7926ec2"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_verdes_y_de_preservaci_ulrg7/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 224952
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_verdes_y_de_preservaci_ulrg7/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 54721
      sha256: "13f267a5f516a7a4b14dbd3fc81f4451fcc6fae570dfa1b9d158dc192cfa27a8"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_verdes_y_de_preservaci_ulrg7/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_verdes_y_de_preservaci_ulrg7/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_verdes_y_de_preservaci_ulrg7/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.313021, -17.436936, -63.195446, -17.283312]
---

# Áreas Verdes y de Preservación Ecológica del Municipio de Montero - PTDI

El mapa presenta las áreas verdes del sector urbano y la zona de preservación ecológica del municipio de Montero, según el PTDI 2021 - 2025.

## Ficha técnica

- **Capa original:** `infospie:layer_areas_verdes_y_de_preservaci_ulrg7`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_verdes_y_de_preservaci_ulrg7`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_verdes_y_de_preservaci_ulrg7)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 310
- **Extensión WGS84:** `[-63.313021, -17.436936, -63.195446, -17.283312]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_verdes_y_de_preservaci_ulrg7/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_verdes_y_de_preservaci_ulrg7) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_areas_verdes_y_de_preservaci_ulrg7`).
[^metadata]: Metadatos de infospie:layer_areas_verdes_y_de_preservaci_ulrg7 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_verdes_y_de_preservaci_ulrg7/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areas_verdes_y_de_preservaci_ulrg7/datapackage.json`).
