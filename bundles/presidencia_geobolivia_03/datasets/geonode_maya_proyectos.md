---
type: "Dataset"
title: "Proyectos de agua potable y saneamiento basico_ riego_ cuencas y gestion de residuos solidos - Bolivia 2012"
description: "Este mapa digital muestra la distribución espacial de los proyectos de agua potable y saneamiento básico, riego, cuencas y gestión integral de residuos sólidos, desarrollados por la Dirección General de Planificación del Ministerio de Medio Ambiente y Agua. También se incluyen los proyectos program…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_maya_proyectos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_maya_proyectos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_maya_proyectos/metadata.json"
    title: "Metadatos de geonode:maya_proyectos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_maya_proyectos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Proyectos de agua potable y saneamiento basico_ riego_ cuencas y gestion de residuos solidos - Bolivia 2012"
    alt_label:
      - "geonode:maya_proyectos"
      - "geodatosbolivia_presidencia_geobolivia_geonode_maya_proyectos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_maya_proyectos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 140928
      sha256: "40fd6a70109a7138c29fefbfda110c860b61c579d32a887f3b0f4c069dbf1d01"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_maya_proyectos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1112749
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_maya_proyectos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 81712
      sha256: "fddf8bddbb78837bb9018147d885eec35c4d4a853635a925ebb4f42edf9bfd48"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_maya_proyectos/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_maya_proyectos/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_maya_proyectos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.569032, -22.709177, -57.797024, -10.38798]
---

# Proyectos de agua potable y saneamiento basico_ riego_ cuencas y gestion de residuos solidos - Bolivia 2012

Este mapa digital muestra la distribución espacial de los proyectos de agua potable y saneamiento básico, riego, cuencas y gestión integral de residuos sólidos, desarrollados por la Dirección General de Planificación del Ministerio de Medio Ambiente y Agua. También se incluyen los proyectos programados, concluidos y en ejecución, ejecutados en el territorio nacional como parte de la política de inversión y financiamiento al sector productivo del Estado.

## Ficha técnica

- **Capa original:** `geonode:maya_proyectos`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_maya_proyectos`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_maya_proyectos)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1352
- **Extensión WGS84:** `[-69.569032, -22.709177, -57.797024, -10.38798]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_maya_proyectos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_maya_proyectos) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_maya_proyectos`).
[^metadata]: Metadatos de geonode:maya_proyectos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_maya_proyectos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_maya_proyectos/datapackage.json`).
