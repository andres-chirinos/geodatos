---
type: "Dataset"
title: "Pozos Exploratorios - YPFB"
description: "El mapa representa la ubicación de pozos exploratorios de hidrocarburos a nivel nacional, información brindada por YPFB, utilizada para el análisis territorial y seguimiento de actividades de exploración en el sector hidrocarburífero."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_pozos_exploratorios_ypfb_3dycsl"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_pozos_exploratorios_ypfb_3dycsl)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_pozos_exploratorios_ypfb_3dycsl/metadata.json"
    title: "Metadatos de infospie:layer_pozos_exploratorios__ypfb_3dycsl en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_pozos_exploratorios_ypfb_3dycsl/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Pozos Exploratorios - YPFB"
    alt_label:
      - "infospie:layer_pozos_exploratorios__ypfb_3dycsl"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_pozos_exploratorios_ypfb_3dycsl"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_pozos_exploratorios_ypfb_3dycsl/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3294
      sha256: "37b534b2ff1fee2af55683cc9c666fe91756978934c1437128fe17f82e4b6a47"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_pozos_exploratorios_ypfb_3dycsl/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2002
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_pozos_exploratorios_ypfb_3dycsl/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18168
      sha256: "b81dd0783eddd0aa9954b872f35461ec942327cec6f0bc8fdabaef958c390a02"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_pozos_exploratorios_ypfb_3dycsl/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_pozos_exploratorios_ypfb_3dycsl/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_pozos_exploratorios_ypfb_3dycsl/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.349588, -22.685715, -63.021753, -16.979043]
---

# Pozos Exploratorios - YPFB

El mapa representa la ubicación de pozos exploratorios de hidrocarburos a nivel nacional, información brindada por YPFB, utilizada para el análisis territorial y seguimiento de actividades de exploración en el sector hidrocarburífero.

## Ficha técnica

- **Capa original:** `infospie:layer_pozos_exploratorios__ypfb_3dycsl`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_pozos_exploratorios_ypfb_3dycsl`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_pozos_exploratorios_ypfb_3dycsl)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-64.349588, -22.685715, -63.021753, -16.979043]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_pozos_exploratorios_ypfb_3dycsl/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_pozos_exploratorios_ypfb_3dycsl) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_pozos_exploratorios_ypfb_3dycsl`).
[^metadata]: Metadatos de infospie:layer_pozos_exploratorios__ypfb_3dycsl en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_pozos_exploratorios_ypfb_3dycsl/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_pozos_exploratorios_ypfb_3dycsl/datapackage.json`).
