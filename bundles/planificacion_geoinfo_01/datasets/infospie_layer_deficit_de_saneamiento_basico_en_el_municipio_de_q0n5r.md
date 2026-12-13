---
type: "Dataset"
title: "Déficit de Saneamiento Básico en el Municipio de Montero - PTDI"
description: "El mapa presenta el porcentaje del déficit de saneamiento básico en el área urbana del municipio de Montero, según el PTDI 2021 - 2025."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_deficit_de_saneamiento_basico_en_e_29a559866515"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_deficit_de_saneamiento_basico_en_e_29a559866515)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deficit_de_saneamiento_basico_en_el_municipio_de_q0n5r/metadata.json"
    title: "Metadatos de infospie:layer_deficit_de_saneamiento_basico_en_el_municipio_de__q0n5r en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deficit_de_saneamiento_basico_en_el_municipio_de_q0n5r/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Déficit de Saneamiento Básico en el Municipio de Montero - PTDI"
    alt_label:
      - "infospie:layer_deficit_de_saneamiento_basico_en_el_municipio_de__q0n5r"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_deficit_de_saneamiento_basico_en_e_29a559866515"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_deficit_de_saneamiento_basico_en_e_29a559866515/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 845455
      sha256: "2a4751190fc49a9787cb7085220aae64e13760597f0319ad800f3ca5ff582ec2"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_deficit_de_saneamiento_basico_en_e_29a559866515/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2218566
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_deficit_de_saneamiento_basico_en_e_29a559866515/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 228771
      sha256: "77ab761443cc829885e0fd19d1d9cdb742b635975f8f9a528e604e549d223c11"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deficit_de_saneamiento_basico_en_el_municipio_de_q0n5r/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deficit_de_saneamiento_basico_en_el_municipio_de_q0n5r/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deficit_de_saneamiento_basico_en_el_municipio_de_q0n5r/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.291933, -17.391312, -63.214621, -17.29115]
---

# Déficit de Saneamiento Básico en el Municipio de Montero - PTDI

El mapa presenta el porcentaje del déficit de saneamiento básico en el área urbana del municipio de Montero, según el PTDI 2021 - 2025.

## Ficha técnica

- **Capa original:** `infospie:layer_deficit_de_saneamiento_basico_en_el_municipio_de__q0n5r`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_deficit_de_saneamiento_basico_en_e_29a559866515`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_deficit_de_saneamiento_basico_en_e_29a559866515)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1940
- **Extensión WGS84:** `[-63.291933, -17.391312, -63.214621, -17.29115]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deficit_de_saneamiento_basico_en_el_municipio_de_q0n5r/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_deficit_de_saneamiento_basico_en_e_29a559866515) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_deficit_de_saneamiento_basico_en_e_29a559866515`).
[^metadata]: Metadatos de infospie:layer_deficit_de_saneamiento_basico_en_el_municipio_de__q0n5r en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deficit_de_saneamiento_basico_en_el_municipio_de_q0n5r/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deficit_de_saneamiento_basico_en_el_municipio_de_q0n5r/datapackage.json`).
