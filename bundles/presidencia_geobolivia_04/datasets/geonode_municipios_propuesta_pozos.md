---
type: "Dataset"
title: "Municipios Propuestos Instalación Pozos_ Bolivia 2020"
description: "El mapa muestra los municipios propuestos para la instalación de pozos, de acuerdo a la recurrencia y nivel de riesgo de sequia se proponen los siguientes municipios para la implementación de pozos de agua. Información obtenida del Viceministerio de Defensa Civil en fecha 29 de agosto del 2020."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_propuesta_pozos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_municipios_propuesta_pozos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_propuesta_pozos/metadata.json"
    title: "Metadatos de geonode:municipios_propuesta_pozos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_propuesta_pozos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Municipios Propuestos Instalación Pozos_ Bolivia 2020"
    alt_label:
      - "geonode:municipios_propuesta_pozos"
      - "geodatosbolivia_presidencia_geobolivia_geonode_municipios_propuesta_pozos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_propuesta_pozos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 485980
      sha256: "956b730748f24cfd7064d9f3193eafdac92b693675dc2086cf0f4d97e7d6f553"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_propuesta_pozos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 926652
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_municipios_propuesta_pozos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 48439
      sha256: "b0ded76b3710115a17f4886fb423a36dcd8323692757e7e8e814bcb6883d14fd"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_propuesta_pozos/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_propuesta_pozos/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_propuesta_pozos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.515781, -22.251404, -62.260919, -12.000007]
---

# Municipios Propuestos Instalación Pozos_ Bolivia 2020

El mapa muestra los municipios propuestos para la instalación de pozos, de acuerdo a la recurrencia y nivel de riesgo de sequia se proponen los siguientes municipios para la implementación de pozos de agua. Información obtenida del Viceministerio de Defensa Civil en fecha 29 de agosto del 2020.

## Ficha técnica

- **Capa original:** `geonode:municipios_propuesta_pozos`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_municipios_propuesta_pozos`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_propuesta_pozos)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-66.515781, -22.251404, -62.260919, -12.000007]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_propuesta_pozos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_municipios_propuesta_pozos) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_municipios_propuesta_pozos`).
[^metadata]: Metadatos de geonode:municipios_propuesta_pozos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_propuesta_pozos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_municipios_propuesta_pozos/datapackage.json`).
