---
type: "Dataset"
title: "Feria Doble Aguinaldo Ciudad de La Paz, Bolivia (2019)"
description: "Información geoespacial de la localización de la feria del \"Doble Aguinaldo\" en el Palacio de Comunicaciones en la ciudad Nuestra Señora de La Paz la dirección es avenida Mariscal Santa Cruz esquina calle Oruro, zona central, que se realiza del 4 al 6 de septiembre del 2019 en horarios de 10:00 am…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_feria_doble_aguinaldo_lpz_092019_db68105d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_feria_doble_aguinaldo_lpz_092019_db68105d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_feria_doble_aguinaldo_lpz_092019_db68105d/metadata.json"
    title: "Metadatos de geonode:feria_doble_aguinaldo_lpz_092019_db68105d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_feria_doble_aguinaldo_lpz_092019_db68105d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Feria Doble Aguinaldo Ciudad de La Paz, Bolivia (2019)"
    alt_label:
      - "geonode:feria_doble_aguinaldo_lpz_092019_db68105d"
      - "geodatosbolivia_planificacion_geobolivia_geonode_feria_doble_aguinaldo_lpz_092019_db68105d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_feria_doble_aguinaldo_lpz_092019_db68105d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3888
      sha256: "2246a7990b89e327a1c4776fefb306b59a246a3f2fa5295275c913125e205126"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_feria_doble_aguinaldo_lpz_092019_db68105d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 950
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_feria_doble_aguinaldo_lpz_092019_db68105d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 16715
      sha256: "bd9bc844e99c483540a12f318615eeee8b116ad0244534b5902a495284778f5f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_feria_doble_aguinaldo_lpz_092019_db68105d/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_feria_doble_aguinaldo_lpz_092019_db68105d/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_feria_doble_aguinaldo_lpz_092019_db68105d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.13551, -16.499319, -68.135094, -16.499039]
---

# Feria Doble Aguinaldo Ciudad de La Paz, Bolivia (2019)

Información geoespacial de la localización de la feria del "Doble Aguinaldo" en el Palacio de Comunicaciones en la ciudad Nuestra Señora de La Paz la dirección es avenida Mariscal Santa Cruz esquina calle Oruro, zona central, que se realiza del 4 al 6 de septiembre del 2019 en horarios de 10:00 am hasta 20:30 pm, es una feria artesanal de manos productoras, no son intermediarios, ellos lo producen, habilitaron 50 casetas para la exposición de productos, entre ellos textiles, cuero y joyería, la población puede comprar con la billetera móvil o en efectivo. Dato obtenido del Ministerio de Desarrollo Productivo y Economía Plural a 4 de septiembre del presente año.

## Ficha técnica

- **Capa original:** `geonode:feria_doble_aguinaldo_lpz_092019_db68105d`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_feria_doble_aguinaldo_lpz_092019_db68105d`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_feria_doble_aguinaldo_lpz_092019_db68105d)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.13551, -16.499319, -68.135094, -16.499039]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_feria_doble_aguinaldo_lpz_092019_db68105d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_feria_doble_aguinaldo_lpz_092019_db68105d) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_feria_doble_aguinaldo_lpz_092019_db68105d`).
[^metadata]: Metadatos de geonode:feria_doble_aguinaldo_lpz_092019_db68105d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_feria_doble_aguinaldo_lpz_092019_db68105d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_feria_doble_aguinaldo_lpz_092019_db68105d/datapackage.json`).
