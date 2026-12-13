---
type: "Dataset"
title: "Ríos principales de las ciudades de La Paz y El Alto (2011)"
description: "Información geoespacial de la distribución y características de los principales afluentes de las ciudades de La Paz y El Alto. Elaborado por el Programa Andino de formación y de Investigación sobre la Vulnerabilidad y los Riesgos urbanos - Bolivia, Ecuador, Perú - PACIVUR en el año 2011."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_rios_la_paz_el_alto_9321c9c8"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_rios_la_paz_el_alto_9321c9c8)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_la_paz_el_alto_9321c9c8/metadata.json"
    title: "Metadatos de geonode:rios_la_paz_el_alto_9321c9c8 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_la_paz_el_alto_9321c9c8/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ríos principales de las ciudades de La Paz y El Alto (2011)"
    alt_label:
      - "geonode:rios_la_paz_el_alto_9321c9c8"
      - "geodatosbolivia_planificacion_geobolivia_geonode_rios_la_paz_el_alto_9321c9c8"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_rios_la_paz_el_alto_9321c9c8/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 84511
      sha256: "af6cc632014ab10437b1106538b070de4ef77e065a2df6f1d2040d1cc80af36b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_rios_la_paz_el_alto_9321c9c8/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 242566
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_rios_la_paz_el_alto_9321c9c8/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 43662
      sha256: "ca7e42a96e84f25d4f16a78ae3bf568c3d56a349b7b6e32db193a85a16564325"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_la_paz_el_alto_9321c9c8/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_la_paz_el_alto_9321c9c8/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_la_paz_el_alto_9321c9c8/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.630186, -16.802859, -68.032681, -16.398309]
---

# Ríos principales de las ciudades de La Paz y El Alto (2011)

Información geoespacial de la distribución y características de los principales afluentes de las ciudades de La Paz y El Alto. Elaborado por el Programa Andino de formación y de Investigación sobre la Vulnerabilidad y los Riesgos urbanos - Bolivia, Ecuador, Perú - PACIVUR en el año 2011.

## Ficha técnica

- **Capa original:** `geonode:rios_la_paz_el_alto_9321c9c8`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_rios_la_paz_el_alto_9321c9c8`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_rios_la_paz_el_alto_9321c9c8)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 142
- **Extensión WGS84:** `[-68.630186, -16.802859, -68.032681, -16.398309]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_la_paz_el_alto_9321c9c8/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_rios_la_paz_el_alto_9321c9c8) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_rios_la_paz_el_alto_9321c9c8`).
[^metadata]: Metadatos de geonode:rios_la_paz_el_alto_9321c9c8 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_la_paz_el_alto_9321c9c8/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rios_la_paz_el_alto_9321c9c8/datapackage.json`).
