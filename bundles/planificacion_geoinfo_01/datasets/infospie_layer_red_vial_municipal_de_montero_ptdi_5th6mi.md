---
type: "Dataset"
title: "Red Vial Municipal de Montero - PTDI"
description: "El mapa muestra la distribución geográfica de la red vial a nivel municipal en Montero, en el departamento de Santa Cruz, así como la clasificación de los caminos por tipo, según el PTDI 2021 - 2025."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_red_vial_municipal_de_montero_ptdi_5th6mi"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_red_vial_municipal_de_montero_ptdi_5th6mi)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_vial_municipal_de_montero_ptdi_5th6mi/metadata.json"
    title: "Metadatos de infospie:layer_red_vial_municipal_de_montero__ptdi_5th6mi en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_vial_municipal_de_montero_ptdi_5th6mi/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red Vial Municipal de Montero - PTDI"
    alt_label:
      - "infospie:layer_red_vial_municipal_de_montero__ptdi_5th6mi"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_red_vial_municipal_de_montero_ptdi_5th6mi"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_red_vial_municipal_de_montero_ptdi_5th6mi/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 138755
      sha256: "14e1b323d9f945b17d309b7d5826d278e9e81f58fb1cc16225dcbcec412885c5"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_red_vial_municipal_de_montero_ptdi_5th6mi/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 801154
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_red_vial_municipal_de_montero_ptdi_5th6mi/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 139796
      sha256: "fdf3c7d24c5dc0798158e2d717191f4a975f9fd1d94209394d5093969680e684"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_vial_municipal_de_montero_ptdi_5th6mi/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_vial_municipal_de_montero_ptdi_5th6mi/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_vial_municipal_de_montero_ptdi_5th6mi/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.331379, -17.419515, -63.130625, -17.254687]
---

# Red Vial Municipal de Montero - PTDI

El mapa muestra la distribución geográfica de la red vial a nivel municipal en Montero, en el departamento de Santa Cruz, así como la clasificación de los caminos por tipo, según el PTDI 2021 - 2025.

## Ficha técnica

- **Capa original:** `infospie:layer_red_vial_municipal_de_montero__ptdi_5th6mi`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_red_vial_municipal_de_montero_ptdi_5th6mi`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_red_vial_municipal_de_montero_ptdi_5th6mi)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1434
- **Extensión WGS84:** `[-63.331379, -17.419515, -63.130625, -17.254687]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_vial_municipal_de_montero_ptdi_5th6mi/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_red_vial_municipal_de_montero_ptdi_5th6mi) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_red_vial_municipal_de_montero_ptdi_5th6mi`).
[^metadata]: Metadatos de infospie:layer_red_vial_municipal_de_montero__ptdi_5th6mi en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_vial_municipal_de_montero_ptdi_5th6mi/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_vial_municipal_de_montero_ptdi_5th6mi/datapackage.json`).
