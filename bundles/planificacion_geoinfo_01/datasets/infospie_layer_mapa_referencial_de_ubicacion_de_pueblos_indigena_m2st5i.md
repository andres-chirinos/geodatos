---
type: "Dataset"
title: "Mapa Referencial de Ubicación de Pueblos Indígenas y Originarios – Viceministerio de Planificación Territorial"
description: "El mapa presenta información sobre la distribución de las etnias en los nueve departamentos, en concordancia con la nueva Constitución Política del Estado, que reconoce la diversidad cultural y lingüística de los pueblos indígenas de Bolivia."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_mapa_referencial_de_ubicacion_de_p_4fe54225b16f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_mapa_referencial_de_ubicacion_de_p_4fe54225b16f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_mapa_referencial_de_ubicacion_de_pueblos_indigena_m2st5i/metadata.json"
    title: "Metadatos de infospie:layer_mapa_referencial_de_ubicacion_de_pueblos_indigena_m2st5i en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_mapa_referencial_de_ubicacion_de_pueblos_indigena_m2st5i/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa Referencial de Ubicación de Pueblos Indígenas y Originarios – Viceministerio de Planificación Territorial"
    alt_label:
      - "infospie:layer_mapa_referencial_de_ubicacion_de_pueblos_indigena_m2st5i"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_mapa_referencial_de_ubicacion_de_p_4fe54225b16f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_mapa_referencial_de_ubicacion_de_p_4fe54225b16f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2033566
      sha256: "7f42be8cb0ae3ccb2d999939b50a27fde2e0004849130fa68e70f865ab468cc2"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_mapa_referencial_de_ubicacion_de_p_4fe54225b16f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 13819022
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_mapa_referencial_de_ubicacion_de_p_4fe54225b16f/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 452611
      sha256: "9f6d05d45e20897c2071b2e13205c4fc92c997320261fa261f5db29acbdf28d9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_mapa_referencial_de_ubicacion_de_pueblos_indigena_m2st5i/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_mapa_referencial_de_ubicacion_de_pueblos_indigena_m2st5i/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_mapa_referencial_de_ubicacion_de_pueblos_indigena_m2st5i/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.575682, -22.56906, -58.304072, -9.955816]
---

# Mapa Referencial de Ubicación de Pueblos Indígenas y Originarios – Viceministerio de Planificación Territorial

El mapa presenta información sobre la distribución de las etnias en los nueve departamentos, en concordancia con la nueva Constitución Política del Estado, que reconoce la diversidad cultural y lingüística de los pueblos indígenas de Bolivia.

## Ficha técnica

- **Capa original:** `infospie:layer_mapa_referencial_de_ubicacion_de_pueblos_indigena_m2st5i`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_mapa_referencial_de_ubicacion_de_p_4fe54225b16f`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_mapa_referencial_de_ubicacion_de_p_4fe54225b16f)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 610
- **Extensión WGS84:** `[-69.575682, -22.56906, -58.304072, -9.955816]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_mapa_referencial_de_ubicacion_de_pueblos_indigena_m2st5i/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_mapa_referencial_de_ubicacion_de_p_4fe54225b16f) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_mapa_referencial_de_ubicacion_de_p_4fe54225b16f`).
[^metadata]: Metadatos de infospie:layer_mapa_referencial_de_ubicacion_de_pueblos_indigena_m2st5i en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_mapa_referencial_de_ubicacion_de_pueblos_indigena_m2st5i/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_mapa_referencial_de_ubicacion_de_pueblos_indigena_m2st5i/datapackage.json`).
