---
type: "Dataset"
title: "Feria de Atención Gratuita del Sistema Único de Salud en las ciudades La Paz y Santa Cruz de la Sierra, Bolivia (2019)"
description: "Información geoespacial de la localización de dos ferias de atención gratuita de salud en las ciudades de La Paz y Santa Cruz de la Sierra organizadas por el Ministerio de Salud habilitando dos hospitales móviles, en La Paz esta instalado en el campo Ferial Chuquiago Marka y en Santa Cruz en la Cen…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_hospitamovil_2depto_salud082019_3b413368"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_hospitamovil_2depto_salud082019_3b413368)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hospitamovil_2depto_salud082019_3b413368/metadata.json"
    title: "Metadatos de geonode:hospitamovil_2depto_salud082019_3b413368 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hospitamovil_2depto_salud082019_3b413368/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Feria de Atención Gratuita del Sistema Único de Salud en las ciudades La Paz y Santa Cruz de la Sierra, Bolivia (2019)"
    alt_label:
      - "geonode:hospitamovil_2depto_salud082019_3b413368"
      - "geodatosbolivia_planificacion_geobolivia_geonode_hospitamovil_2depto_salud082019_3b413368"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_hospitamovil_2depto_salud082019_3b413368/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3822
      sha256: "852d94ae40990a36b9c5b009ba3e5814739d8730eb0668da2e7d7a88341626ba"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_hospitamovil_2depto_salud082019_3b413368/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1344
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_hospitamovil_2depto_salud082019_3b413368/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17793
      sha256: "e1887276c37c42e31519cbd113a37774bfd5273d71a5134107635a98b5ccfb20"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hospitamovil_2depto_salud082019_3b413368/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hospitamovil_2depto_salud082019_3b413368/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hospitamovil_2depto_salud082019_3b413368/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.096481, -17.787517, -63.179427, -16.536885]
---

# Feria de Atención Gratuita del Sistema Único de Salud en las ciudades La Paz y Santa Cruz de la Sierra, Bolivia (2019)

Información geoespacial de la localización de dos ferias de atención gratuita de salud en las ciudades de La Paz y Santa Cruz de la Sierra organizadas por el Ministerio de Salud habilitando dos hospitales móviles, en La Paz esta instalado en el campo Ferial Chuquiago Marka y en Santa Cruz en la Central Obrera Departamental (COD), cuentan con más de 20 especialidades, servicios de farmacia, laboratorio y ecografías de manera gratuita, en horarios de atención de 8 de la mañana a 4 de la tarde que inicia el 21 de agosto del presente. Información obtenida por el Ministerio de Salud.

## Ficha técnica

- **Capa original:** `geonode:hospitamovil_2depto_salud082019_3b413368`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_hospitamovil_2depto_salud082019_3b413368`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_hospitamovil_2depto_salud082019_3b413368)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-68.096481, -17.787517, -63.179427, -16.536885]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hospitamovil_2depto_salud082019_3b413368/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_hospitamovil_2depto_salud082019_3b413368) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_hospitamovil_2depto_salud082019_3b413368`).
[^metadata]: Metadatos de geonode:hospitamovil_2depto_salud082019_3b413368 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hospitamovil_2depto_salud082019_3b413368/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_hospitamovil_2depto_salud082019_3b413368/datapackage.json`).
