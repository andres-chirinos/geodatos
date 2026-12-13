---
type: "Dataset"
title: "Vulnerabilidad en el Municipio de Camiri - PTDI"
description: "El mapa muestra la vulnerabilidad en sus diferentes niveles en el municipio de Camiri, según el PTDI 2021 - 2025."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_en_el_municipio_de_06783525a619"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_en_el_municipio_de_06783525a619)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_en_el_municipio_de_camiri_ptdi_oknet/metadata.json"
    title: "Metadatos de infospie:layer_vulnerabilidad_en_el_municipio_de_camiri__ptdi_oknet en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_en_el_municipio_de_camiri_ptdi_oknet/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Vulnerabilidad en el Municipio de Camiri - PTDI"
    alt_label:
      - "infospie:layer_vulnerabilidad_en_el_municipio_de_camiri__ptdi_oknet"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_en_el_municipio_de_06783525a619"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_en_el_municipio_de_06783525a619/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 132239
      sha256: "6c510bc5c15865666592eed4ced288022f1e923609bd62cd9605a3a19e9282cc"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_en_el_municipio_de_06783525a619/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3921578
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_en_el_municipio_de_06783525a619/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 180497
      sha256: "ab46a646ae201dce5a76936e487d4151748387c5318aa84b3dea4f1ee6ad9568"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_en_el_municipio_de_camiri_ptdi_oknet/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_en_el_municipio_de_camiri_ptdi_oknet/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_en_el_municipio_de_camiri_ptdi_oknet/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.686651, -20.156927, -63.340456, -19.879748]
---

# Vulnerabilidad en el Municipio de Camiri - PTDI

El mapa muestra la vulnerabilidad en sus diferentes niveles en el municipio de Camiri, según el PTDI 2021 - 2025.

## Ficha técnica

- **Capa original:** `infospie:layer_vulnerabilidad_en_el_municipio_de_camiri__ptdi_oknet`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_en_el_municipio_de_06783525a619`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_en_el_municipio_de_06783525a619)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3514
- **Extensión WGS84:** `[-63.686651, -20.156927, -63.340456, -19.879748]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_en_el_municipio_de_camiri_ptdi_oknet/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_en_el_municipio_de_06783525a619) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vulnerabilidad_en_el_municipio_de_06783525a619`).
[^metadata]: Metadatos de infospie:layer_vulnerabilidad_en_el_municipio_de_camiri__ptdi_oknet en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_en_el_municipio_de_camiri_ptdi_oknet/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vulnerabilidad_en_el_municipio_de_camiri_ptdi_oknet/datapackage.json`).
