---
type: "Dataset"
title: "Localización de Ferias Municipio El Alto (2012)"
description: "Información geoespacial de la localización de las Ferias reguladas por el Gobierno Autónomo Municipal de El Alto, registradas hasta el año 2012, los asentamientos en vía pública (Ferias) en diferentes zonas y distritos, donde existe la compra y venta de todo tipo de productos, es una de las activid…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_elalto_ferias_48ee56d1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_elalto_ferias_48ee56d1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_ferias_48ee56d1/metadata.json"
    title: "Metadatos de geonode:elalto_ferias_48ee56d1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_ferias_48ee56d1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de Ferias Municipio El Alto (2012)"
    alt_label:
      - "geonode:elalto_ferias_48ee56d1"
      - "geodatosbolivia_planificacion_geobolivia_geonode_elalto_ferias_48ee56d1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_elalto_ferias_48ee56d1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 17226
      sha256: "71e36ca3be6cd0e66e263f904d782823618de716e50666f80de4416846fcaddc"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_elalto_ferias_48ee56d1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 43344
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_elalto_ferias_48ee56d1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 27035
      sha256: "d45b733c489dd4907378f20820772fff33854b4f279146ce419d51ca224fd772"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_ferias_48ee56d1/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_ferias_48ee56d1/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_ferias_48ee56d1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.248268, -16.566955, -68.150049, -16.4801]
---

# Localización de Ferias Municipio El Alto (2012)

Información geoespacial de la localización de las Ferias reguladas por el Gobierno Autónomo Municipal de El Alto, registradas hasta el año 2012, los asentamientos en vía pública (Ferias) en diferentes zonas y distritos, donde existe la compra y venta de todo tipo de productos, es una de las actividades de mayor representación en cuanto al comercio informal en el Municipio de El Alto. Información obtenida del Altas Geográfico del Municipio de El Alto presentado el año 2015 por la Infraestructura de Datos Espaciales - El Alto.

## Ficha técnica

- **Capa original:** `geonode:elalto_ferias_48ee56d1`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_elalto_ferias_48ee56d1`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_elalto_ferias_48ee56d1)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 46
- **Extensión WGS84:** `[-68.248268, -16.566955, -68.150049, -16.4801]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_ferias_48ee56d1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_elalto_ferias_48ee56d1) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_elalto_ferias_48ee56d1`).
[^metadata]: Metadatos de geonode:elalto_ferias_48ee56d1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_ferias_48ee56d1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_elalto_ferias_48ee56d1/datapackage.json`).
