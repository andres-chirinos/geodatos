---
type: "Dataset"
title: "Plan Director Cuenca Río Rocha - Proyectos Agropecuarios_ Bolivia"
description: "El mapa muestra los 141 proyectos agropecuarios realizados en el Cuenca del Río Rocha del departamento de Cochabamba, desde 2011 al 2017, son parte del Programa Empoderar del Viceministerio de Desarrollo Rural y Agropecuario (VDRA), los rubros son: Alfalfa, Artesanía, Cebolla, Durazno, Electrificac…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crocha_proyempoderar"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_crocha_proyempoderar)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_proyempoderar/metadata.json"
    title: "Metadatos de geonode:crocha_proyempoderar en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_proyempoderar/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Rocha - Proyectos Agropecuarios_ Bolivia"
    alt_label:
      - "geonode:crocha_proyempoderar"
      - "geodatosbolivia_presidencia_geobolivia_geonode_crocha_proyempoderar"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crocha_proyempoderar/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 21841
      sha256: "a1b75fb0a08bc11765b17c0ef69f4aa753096df16e7735664336048e70875432"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crocha_proyempoderar/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 87178
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_crocha_proyempoderar/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 43215
      sha256: "9cffdcb136e61d27fcc1ee4576fb0896704b6732fd51132771af1d2546cf0abb"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_proyempoderar/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_proyempoderar/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_proyempoderar/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.449997, -17.823975, -65.687469, -17.24]
---

# Plan Director Cuenca Río Rocha - Proyectos Agropecuarios_ Bolivia

El mapa muestra los 141 proyectos agropecuarios realizados en el Cuenca del Río Rocha del departamento de Cochabamba, desde 2011 al 2017, son parte del Programa Empoderar del Viceministerio de Desarrollo Rural y Agropecuario (VDRA), los rubros son: Alfalfa, Artesanía, Cebolla, Durazno, Electrificación, Flores de corte, Haba, Hortalizas, Leche, Maíz, Miel, Tomate, Tejido, Producción Porcina, Vial, Saneamiento. Información obtenida del del Viceministerio de Recursos Hídricos y Riego, ha agosto del 2017.

## Ficha técnica

- **Capa original:** `geonode:crocha_proyempoderar`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_crocha_proyempoderar`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crocha_proyempoderar)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 141
- **Extensión WGS84:** `[-66.449997, -17.823975, -65.687469, -17.24]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_proyempoderar/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_crocha_proyempoderar) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_crocha_proyempoderar`).
[^metadata]: Metadatos de geonode:crocha_proyempoderar en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_proyempoderar/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_crocha_proyempoderar/datapackage.json`).
