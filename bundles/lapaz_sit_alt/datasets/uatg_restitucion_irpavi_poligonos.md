---
type: "Dataset"
title: "Resitucion Irpavi Poligonos"
description: "Capa vectorial uatg:restitucion_irpavi_poligonos de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit_alt"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_uatg_restitucion_irpavi_poligonos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_uatg_restitucion_irpavi_poligonos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/uatg_restitucion_irpavi_poligonos/metadata.json"
    title: "Metadatos de uatg:restitucion_irpavi_poligonos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/uatg_restitucion_irpavi_poligonos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Resitucion Irpavi Poligonos"
    alt_label:
      - "uatg:restitucion_irpavi_poligonos"
      - "geodatosbolivia_lapaz_sit_alt_uatg_restitucion_irpavi_poligonos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_uatg_restitucion_irpavi_poligonos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 290496
      sha256: "47712e98c75368723750125e501700231b3d00535337ac7e4cc001d19b8ca1c9"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_uatg_restitucion_irpavi_poligonos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1501483
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_uatg_restitucion_irpavi_poligonos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 150182
      sha256: "cc67241b4d2fcea99498ca26798aa403eedb9875f3bee5d9fa6b98e31fc41dd7"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit_alt.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/uatg_restitucion_irpavi_poligonos/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/uatg_restitucion_irpavi_poligonos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/uatg_restitucion_irpavi_poligonos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.091582, -16.537631, -68.079558, -16.495522]
---

# Resitucion Irpavi Poligonos

Capa vectorial uatg:restitucion_irpavi_poligonos de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `uatg:restitucion_irpavi_poligonos`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_uatg_restitucion_irpavi_poligonos`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_uatg_restitucion_irpavi_poligonos)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 2788
- **Extensión WGS84:** `[-68.091582, -16.537631, -68.079558, -16.495522]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/uatg_restitucion_irpavi_poligonos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_uatg_restitucion_irpavi_poligonos) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_uatg_restitucion_irpavi_poligonos`).
[^metadata]: Metadatos de uatg:restitucion_irpavi_poligonos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/uatg_restitucion_irpavi_poligonos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/uatg_restitucion_irpavi_poligonos/datapackage.json`).
