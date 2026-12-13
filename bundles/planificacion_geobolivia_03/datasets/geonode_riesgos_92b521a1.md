---
type: "Dataset"
title: "Zonas de riesgo en Bolivia (2002)"
description: "Se elaboró mediante la identificación de las amenazas, el análisis de la vulnerabilidad de los asentamientos humanos para finalmente determinar las zonas de riesgo en el territorio nacional y esta directamente relacionado con el grado de desarrollo de una sociedad, cabe mencionar que una amenaza se…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_riesgos_92b521a1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_riesgos_92b521a1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgos_92b521a1/metadata.json"
    title: "Metadatos de geonode:riesgos_92b521a1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgos_92b521a1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Zonas de riesgo en Bolivia (2002)"
    alt_label:
      - "geonode:riesgos_92b521a1"
      - "geodatosbolivia_planificacion_geobolivia_geonode_riesgos_92b521a1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_riesgos_92b521a1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3026828
      sha256: "c711252ad12060787f8f10275ede9a986d4121466ace7211001bcea52aad55fc"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_riesgos_92b521a1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7845144
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_riesgos_92b521a1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1030899
      sha256: "6f6ebbd2b255e4ef43de15dd1b1ddfb5db17adc29bc34b4d5cdb6f8ce151a53e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgos_92b521a1/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgos_92b521a1/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgos_92b521a1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.62049, -22.892281, -57.589981, -10.527921]
---

# Zonas de riesgo en Bolivia (2002)

Se elaboró mediante la identificación de las amenazas, el análisis de la vulnerabilidad de los asentamientos humanos para finalmente determinar las zonas de riesgo en el territorio nacional y esta directamente relacionado con el grado de desarrollo de una sociedad, cabe mencionar que una amenaza se constituye en riesgo cuando existe una interacción con la vulnerabilidad que tiene el asentamiento humano frente a la amenaza. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo en el año 2002 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:riesgos_92b521a1`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_riesgos_92b521a1`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_riesgos_92b521a1)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-69.62049, -22.892281, -57.589981, -10.527921]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgos_92b521a1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_riesgos_92b521a1) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_riesgos_92b521a1`).
[^metadata]: Metadatos de geonode:riesgos_92b521a1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgos_92b521a1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_riesgos_92b521a1/datapackage.json`).
